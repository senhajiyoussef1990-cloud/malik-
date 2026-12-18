// Test du parcours complet d'une lettre, sans vrai paiement : SumUp et Resend sont simulés,
// le stockage est en mémoire.  Usage : npm test
import assert from "node:assert/strict";

globalThis.__STOCKAGE_TEST__ = {};
Object.assign(process.env, {
  SUMUP_API_KEY: "cle-de-test", SUMUP_MERCHANT_CODE: "MTEST123", URL: "https://site.test",
  RESEND_API_KEY: "cle-resend-test", EMAIL_FROM: "Lettres <lettres@site.test>",
  ANTHROPIC_API_KEY: "cle-anthropic-test",
});

// ---- Fausse page de résultats de la BCE (même structure que kbopub)
const ligneKbo = (classe, genre, unites, nom, adresse) => `<tr class="${classe}"><td>1</td><td>${genre}</td>
  <td><a>0202.239.951</a></td><td><strong>${unites}</strong> unités</td><td>${nom}</td><td>${adresse}</td></tr>`;
const FAUX_KBO = `<table id="onderneminglistfonetisch">
  ${ligneKbo("odd", "ENT PM Actif", 3, "PETIT PROXIMUS", "Rue de la Gare 1<br/>5000 Namur")}
  ${ligneKbo("even", "ENT PM Actif", 812, "Proximus", "Boulevard du Roi AlbertII 27<br/>1030 Schaerbeek")}
  ${ligneKbo("odd", "ENT PM Arrêté", 9, "PROXIMUS FERMEE", "Rue X 1<br/>1000 Bruxelles")}
  ${ligneKbo("even", "ENT PM Actif", 1, "PROXIMUS NL", "Straat 1<br/>2130 KC Hoofddorp")}
  ${ligneKbo("odd", "ENT PP Actif", 1, "Jean Proximus", "Rue Y 2<br/>1000 Bruxelles")}
</table>`;

// ---- Faux SumUp + faux Resend
const paiements = new Map();
const emails = [];
const clesResend = new Map();
const etatsResend = {}; // id d'e-mail -> dernier événement Resend (delivered, bounced…)
let resendEnPanne = false;
let prochainEtat = null;
const appelsIa = [];
let reponseIa = { json: {} }; // ce que la fausse IA répond à la prochaine lecture de facture // { status, amount? } appliqué à la prochaine lecture
globalThis.fetch = async (url, opts = {}) => {
  const u = String(url);
  const rep = (corps, status = 200) => new Response(JSON.stringify(corps), { status });
  if (u.startsWith("https://recherche-entreprises.api.gouv.fr/search")) {
    return rep({ results: [
      { nom_complet: "SOCIETE FERMEE", etat_administratif: "C", siege: { code_postal: "75001", libelle_commune: "PARIS", libelle_voie: "X" } },
      { nom_complet: "PETITE MAIF", etat_administratif: "A", categorie_entreprise: "PME",
        siege: { numero_voie: "55", type_voie: "RUE", libelle_voie: "PAUL VAILLANT COUTURIER", code_postal: "62232", libelle_commune: "ANNEZIN" } },
      { nom_complet: "MUTUELLE ASSURANCE INSTITUTEUR FRANCE (MAIF)", etat_administratif: "A", categorie_entreprise: "GE",
        siege: { complement_adresse: "13 A 15", numero_voie: "13", type_voie: "AVENUE", libelle_voie: "DE LA REPUBLIQUE", code_postal: "79000", libelle_commune: "NIORT" } },
    ] });
  }
  if (u.startsWith("https://kbopub.economie.fgov.be/")) return new Response(FAUX_KBO);
  if (u.startsWith("https://api.anthropic.com/v1/messages")) {
    const b = JSON.parse(opts.body);
    appelsIa.push(b);
    return new Response(JSON.stringify({ id: "msg_1", type: "message", role: "assistant", model: b.model,
      stop_reason: reponseIa.stop || "end_turn", content: [{ type: "text", text: JSON.stringify(reponseIa.json) }],
      usage: { input_tokens: 1500, output_tokens: 200 } }), { headers: { "Content-Type": "application/json" } });
  }
  assert.equal(opts.headers?.Authorization?.startsWith("Bearer "), true, "en-tête d'authentification");
  if (u === "https://api.sumup.com/v0.1/checkouts" && opts.method === "POST") {
    const b = JSON.parse(opts.body);
    const id = `chk_${paiements.size + 1}`;
    paiements.set(id, { ...b, id, status: "PENDING" });
    return rep({ ...paiements.get(id), hosted_checkout_url: `https://checkout.sumup.com/pay/${id}` }, 201);
  }
  const m = u.match(/^https:\/\/api\.sumup\.com\/v0\.1\/checkouts\/(.+)$/);
  if (m) {
    const p = paiements.get(decodeURIComponent(m[1]));
    if (!p) return rep({ error_code: "NOT_FOUND" }, 404);
    if (prochainEtat) { Object.assign(p, prochainEtat); prochainEtat = null; }
    return rep(p);
  }
  if (u === "https://api.resend.com/emails") {
    if (resendEnPanne) return rep({ message: "panne" }, 500);
    const cle = opts.headers["Idempotency-Key"];
    if (cle && clesResend.has(cle)) return rep({ id: clesResend.get(cle) }); // même message : pas de doublon
    const id = `em_${emails.length + 1}`;
    if (cle) clesResend.set(cle, id);
    emails.push({ ...JSON.parse(opts.body), id, cle });
    return rep({ id });
  }
  const e = u.match(/^https:\/\/api\.resend\.com\/emails\/(.+)$/);
  if (e) return rep({ id: e[1], last_event: etatsResend[e[1]] || "sent" });
  throw new Error("URL inattendue : " + u);
};

const { MODELES, PAR_ID, PRIX_ENVOI_EMAIL, PRIX_LETTRE, valider, rediger, masquer } = await import("../netlify/functions/_lib/modeles.mjs");
const { lettreEnPdf } = await import("../netlify/functions/_lib/pdf.mjs");
const { default: apercu } = await import("../netlify/functions/apercu.mjs");
const { default: acheter } = await import("../netlify/functions/acheter.mjs");
const { default: commande } = await import("../netlify/functions/commande.mjs");
const { default: webhook } = await import("../netlify/functions/sumup-webhook.mjs");
const { default: telecharger } = await import("../netlify/functions/telecharger.mjs");
const { purger } = await import("../netlify/functions/purge.mjs");
const { commandes } = await import("../netlify/functions/_lib/stockage.mjs");

const B = "https://site.test";
const post = (chemin, corps) => new Request(B + chemin, {
  method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(corps),
});
const get = (chemin) => new Request(B + chemin);
let ok = 0;
const etape = async (nom, fn) => { await fn(); ok++; console.log("  ✔", nom); };

/** Remplit tous les champs d'un modèle avec des valeurs plausibles. */
function remplir(m) {
  const d = {};
  for (const c of m.champs) {
    const t = c.type || "text";
    if (t === "checkbox") d[c.id] = true;
    else if (t === "date") d[c.id] = "2026-06-15";
    else if (t === "select") d[c.id] = c.options.find((o) => o.v)?.v ?? "";
    else if (c.id === "cp" || c.id === "org_cp") d[c.id] = "75001";
    else if (c.id === "montant") d[c.id] = "49,90";
    else d[c.id] = `Valeur ${c.id}`;
  }
  return d;
}

console.log("Modèles :");
await etape(`les ${MODELES.length} modèles produisent une lettre et un PDF valides`, async () => {
  for (const m of MODELES) {
    const { donnees, erreurs } = valider(m, remplir(m));
    assert.deepEqual(erreurs, [], `${m.id} : ${erreurs}`);
    const l = rediger(m, donnees, "2026-12-18");
    assert.ok(l.objet && l.paragraphes.length >= 2, m.id);
    assert.ok(masquer(l).paragraphes.some((p) => p.masque), `${m.id} : rien n'est masqué dans l'aperçu`);
    for (const p of l.paragraphes) assert.ok(!/undefined|NaN|\[object/.test(p.t), `${m.id} : ${p.t}`);
    const pdf = await lettreEnPdf(l, m.titre);
    assert.equal(new TextDecoder().decode(pdf.slice(0, 5)), "%PDF-");
  }
});
await etape("les lettres belges existent en français et en néerlandais", async () => {
  const belges = MODELES.filter((m) => m.pays === "be");
  assert.ok(belges.length >= 8);
  for (const m of belges) {
    const { donnees } = valider(m, { ...remplir(m), cp: "1000", org_cp: "1030" });
    const nl = rediger(m, donnees, "2026-12-18", { langue: "nl", ui: "nl" });
    const fr = rediger(m, donnees, "2026-12-18", { langue: "fr", ui: "fr" });
    assert.equal(nl.langue, "nl");
    assert.notEqual(nl.paragraphes[0].t, fr.paragraphes[0].t, `${m.id} : paragraphe non traduit`);
    assert.match(nl.envoi + nl.salutation, /Aangetekend|Geachte/, m.id);
    for (const p of nl.paragraphes) assert.ok(!/undefined|NaN|\[object/.test(p.t), `${m.id} : ${p.t}`);
    assert.equal(new TextDecoder().decode((await lettreEnPdf(nl, m.titre)).slice(0, 5)), "%PDF-");
  }
  const fr = MODELES.find((m) => m.pays === "fr");
  assert.equal(rediger(fr, valider(fr, remplir(fr)).donnees, "2026-12-18", { langue: "nl", ui: "nl" }).langue, "fr",
    "une lettre pour la France reste en français");
});
await etape("Pays-Bas : lettres en néerlandais, formules néerlandaises, pas d'annuaire", async () => {
  const nl = MODELES.filter((m) => m.pays === "nl");
  assert.ok(nl.length >= 9);
  for (const m of nl) {
    const l = rediger(m, valider(m, remplir(m)).donnees, "2026-12-18", { langue: "fr", ui: "fr" });
    assert.equal(l.langue, "nl", `${m.id} : une lettre néerlandaise reste en néerlandais`);
    assert.equal(l.envoi, "Aangetekend");
    assert.equal(l.salutation, "Geachte heer, mevrouw,");
  }
  const { einddatumHuur } = await import("../netlify/functions/_lib/modeles_nl.mjs");
  assert.deepEqual(einddatumHuur("2026-12-18"), { recu: "2026-12-21", fin: "2027-01-31" });
  assert.equal(einddatumHuur("2026-12-18", "2027-03-31").fin, "2027-03-31", "date plus tardive choisie");
  const { default: organismes } = await import("../netlify/functions/organismes.mjs");
  assert.deepEqual((await (await organismes(get("/api/organismes?q=kpn&pays=nl"))).json()).resultats, []);
});
await etape("renon : préavis de 3 mois à partir du 1er du mois suivant", async () => {
  const { preavisBail } = await import("../netlify/functions/_lib/modeles_be.mjs");
  const p = preavisBail({ type_bail: "neuf", date_bail: "2024-06-01" }, "2026-12-18");
  assert.equal(p.debut, "2027-01-01");
  assert.equal(p.fin, "2027-03-31");
  assert.equal(p.mois, 1, "bail qui finit pendant sa 3e année : 1 mois d'indemnité");
});
await etape("chaque texte du site a sa traduction néerlandaise et anglaise", async () => {
  const { execFileSync } = await import("node:child_process");
  const sortie = JSON.parse(execFileSync(process.execPath, ["outils/traductions.mjs", "--json"], { encoding: "utf8" })
    .replace(/^[^{]*/, ""));
  assert.deepEqual(sortie, { nl: [], en: [] });
});
await etape("les champs obligatoires vides sont signalés, le texte est nettoyé", async () => {
  const m = PAR_ID["box-internet"];
  const { erreurs } = valider(m, {});
  assert.ok(erreurs.length >= 5);
  const { donnees } = valider(m, { ...remplir(m), nom: "  Du\u0000pont \n  ", organisme: "x".repeat(500) });
  assert.equal(donnees.nom, "Dupont");
  assert.equal(donnees.organisme.length, 120);
});

console.log("Recherche du destinataire :");
const { default: organismes } = await import("../netlify/functions/organismes.mjs");
await etape("le nom suffit : adresse de résiliation connue, sinon siège social officiel", async () => {
  const bouygues = (await (await organismes(get("/api/organismes?q=bbox"))).json()).resultats;
  assert.equal(bouygues[0].nom, "Bouygues Telecom");
  assert.equal(bouygues[0].source, "resiliation");
  assert.equal(bouygues[0].cp, "60643");
  const maif = (await (await organismes(get("/api/organismes?q=maif"))).json()).resultats;
  assert.equal(maif.length, 2, "les sociétés fermées sont écartées");
  assert.deepEqual(maif[0], { nom: "MUTUELLE ASSURANCE INSTITUTEUR FRANCE (MAIF)", service: "", adresse: "13 à 15 Avenue de la Republique",
    cp: "79000", ville: "Niort", source: "siege" }, "grandes entreprises en premier, adresse lisible");
  assert.deepEqual((await (await organismes(get("/api/organismes?q=a"))).json()).resultats, []);
});
await etape("Belgique : sièges de la BCE, sociétés actives et adresses belges uniquement", async () => {
  const r = (await (await organismes(get("/api/organismes?q=proximus&pays=be"))).json()).resultats;
  assert.deepEqual(r.map((x) => x.nom), ["Proximus", "PETIT PROXIMUS"], "la plus grande d'abord");
  assert.deepEqual(r[0], { nom: "Proximus", service: "", adresse: "Boulevard du Roi Albert II 27", cp: "1030",
    ville: "Schaerbeek", source: "siege" });
});

console.log("Aperçu gratuit :");
const m = PAR_ID["box-internet"];
const donnees = remplir(m);
await etape("l'aperçu masque les paragraphes juridiques, sans laisser fuiter le texte", async () => {
  const r = await apercu(post("/api/apercu", { type: m.id, donnees }));
  assert.equal(r.status, 200);
  const { lettre, erreurs } = await r.json();
  assert.deepEqual(erreurs, []);
  const vrai = rediger(m, valider(m, donnees).donnees);
  const masques = lettre.paragraphes.filter((p) => p.masque);
  assert.ok(masques.length > 0);
  const texteApercu = JSON.stringify(lettre);
  for (const p of vrai.paragraphes.filter((p) => p.juridique)) assert.ok(!texteApercu.includes(p.t));
  assert.ok(!/L\d{3}-\d/.test(masques.map((p) => p.t).join(" ")), "aucun article de loi lisible");
  assert.equal((await apercu(post("/api/apercu", { type: "inconnu", donnees }))).status, 400);
});

console.log("Achat :");
await etape("refuse un type inconnu, un e-mail invalide, l'absence d'accord ou un formulaire incomplet", async () => {
  const base = { type: m.id, donnees, email: "a@b.fr", accord: true };
  assert.equal((await acheter(post("/api/acheter", { ...base, type: "x" }))).status, 400);
  assert.equal((await acheter(post("/api/acheter", { ...base, email: "pasunemail" }))).status, 400);
  assert.equal((await acheter(post("/api/acheter", { ...base, accord: "oui" }))).status, 400);
  const r = await acheter(post("/api/acheter", { ...base, donnees: { nom: "X" } }));
  assert.equal(r.status, 400);
  assert.match((await r.json()).erreur, /Formulaire incomplet/);
  assert.equal((await acheter(get("/api/acheter"))).status, 405);
  assert.equal(paiements.size, 0, "aucun paiement créé");
});

let ref, chk;
await etape("crée un paiement SumUp au prix fixé par le serveur", async () => {
  const r = await acheter(post("/api/acheter", { type: m.id, donnees, email: "Client@Exemple.fr", accord: true, montant: 0.01 }));
  assert.equal(r.status, 200);
  const { url } = await r.json();
  chk = url.split("/").pop();
  const p = paiements.get(chk);
  assert.equal(p.amount, PRIX_LETTRE);
  assert.equal(p.currency, "EUR");
  assert.equal(p.merchant_code, "MTEST123");
  assert.equal(p.hosted_checkout.enabled, true);
  ref = p.checkout_reference;
  assert.equal(p.redirect_url, `${B}/fr-fr/commande.html?ref=${ref}`);
  assert.equal(p.return_url, `${B}/api/sumup-webhook`);
  const cmd = await commandes().get(ref, { type: "json" });
  assert.equal(cmd.email, "client@exemple.fr");
  assert.equal(cmd.donnees.date.length, 10, "date de la lettre figée");
});

await etape("avant paiement : en attente, et pas de téléchargement", async () => {
  const r = await commande(get(`/api/commande?ref=${ref}`));
  assert.equal((await r.json()).statut, "en_attente");
  assert.equal((await telecharger(get(`/api/telecharger?ref=${ref}`))).status, 404);
});

await etape("un paiement PAID d'un mauvais montant est ignoré", async () => {
  prochainEtat = { status: "PAID", amount: 0.5 };
  const r = await commande(get(`/api/commande?ref=${ref}`));
  assert.equal((await r.json()).statut, "en_attente");
  paiements.get(chk).amount = PRIX_LETTRE;
  paiements.get(chk).status = "PENDING";
});

await etape("webhook inconnu ignoré ; webhook PAID : commande payée, un seul e-mail", async () => {
  assert.equal((await webhook(post("/api/sumup-webhook", { event_type: "AUTRE", id: chk }))).status, 204);
  prochainEtat = { status: "PAID", transaction_code: "TX1" };
  assert.ok((await webhook(post("/api/sumup-webhook", { event_type: "CHECKOUT_STATUS_CHANGED", id: chk }))).status < 300);
  await webhook(post("/api/sumup-webhook", { event_type: "CHECKOUT_STATUS_CHANGED", id: chk }));
  await commande(get(`/api/commande?ref=${ref}`));
  assert.equal(emails.length, 1);
  assert.deepEqual(emails[0].to, ["client@exemple.fr"]);
  assert.ok(emails[0].html.includes(`/fr-fr/commande.html?ref=${ref}`));
});

await etape("page de commande : lien de téléchargement, e-mail masqué, pièces jointes", async () => {
  const res = await (await commande(get(`/api/commande?ref=${ref}`))).json();
  assert.equal(res.statut, "payee");
  assert.equal(res.email, "c•••@exemple.fr");
  assert.equal(res.lien, `/api/telecharger?ref=${ref}`);
  assert.ok(Array.isArray(res.pj));
});

await etape("téléchargement : PDF complet", async () => {
  const r = await telecharger(get(`/api/telecharger?ref=${ref}`));
  assert.equal(r.status, 200);
  assert.equal(r.headers.get("Content-Type"), "application/pdf");
  const octets = new Uint8Array(await r.arrayBuffer());
  assert.equal(new TextDecoder().decode(octets.slice(0, 5)), "%PDF-");
  assert.ok(octets.length > 1500);
});

await etape("références inventées rejetées ; limite de téléchargements", async () => {
  assert.equal((await telecharger(get("/api/telecharger?ref=../../etc"))).status, 400);
  assert.equal((await commande(get("/api/commande?ref=00000000-0000-4000-8000-000000000000"))).status, 404);
  for (let i = 0; i < 9; i++) assert.equal((await telecharger(get(`/api/telecharger?ref=${ref}`))).status, 200);
  assert.equal((await telecharger(get(`/api/telecharger?ref=${ref}`))).status, 429);
});

await etape("paiement refusé : la page indique l'échec", async () => {
  const r = await acheter(post("/api/acheter", { type: m.id, donnees, email: "b@c.fr", accord: true }));
  const id = (await r.json()).url.split("/").pop();
  const ref2 = paiements.get(id).checkout_reference;
  prochainEtat = { status: "FAILED" };
  const res = await (await commande(get(`/api/commande?ref=${ref2}`))).json();
  assert.equal(res.statut, "echec");
  assert.equal(res.type, m.id);
});

await etape("Belgique en néerlandais : retour sur /be-nl/, lettre en néerlandais, e-mail traduit", async () => {
  const mb = PAR_ID["be-energie"];
  const r = await acheter(post("/api/acheter", { type: mb.id, donnees: { ...remplir(mb), cp: "1000" }, email: "klant@voorbeeld.be",
    accord: true, langue: "nl", langue_lettre: "nl" }));
  assert.equal(r.status, 200);
  const p = paiements.get((await r.json()).url.split("/").pop());
  assert.match(p.redirect_url, /\/be-nl\/commande\.html\?ref=/);
  const cmd = await commandes().get(p.checkout_reference, { type: "json" });
  assert.equal(cmd.langue, "nl");
  assert.equal(cmd.langue_lettre, "nl");
  prochainEtat = { status: "PAID" };
  await webhook(post("/api/sumup-webhook", { event_type: "CHECKOUT_STATUS_CHANGED", id: p.id }));
  const mail = emails.at(-1);
  assert.match(mail.subject, /Je brief is klaar/);
  assert.ok(mail.html.includes(`/be-nl/commande.html?ref=${p.checkout_reference}`));
  const pdf = await telecharger(get(`/api/telecharger?ref=${p.checkout_reference}`));
  assert.equal(pdf.status, 200);
  const res = await (await commande(get(`/api/commande?ref=${p.checkout_reference}&langue=nl`))).json();
  assert.equal(res.statut, "payee");
});

await etape("rappel dans 11 mois : seulement si demandé, annulable, un seul e-mail puis adresse effacée", async () => {
  const { magasin } = await import("../netlify/functions/_lib/stockage.mjs");
  const { envoyerRappelsDus } = await import("../netlify/functions/_lib/rappels.mjs");
  const { default: rappel } = await import("../netlify/functions/rappel.mjs");
  const acheterPayer = async (corps) => {
    const r = await acheter(post("/api/acheter", { type: m.id, donnees, accord: true, ...corps }));
    const p = paiements.get((await r.json()).url.split("/").pop());
    prochainEtat = { status: "PAID" };
    await webhook(post("/api/sumup-webhook", { event_type: "CHECKOUT_STATUS_CHANGED", id: p.id }));
    return p.checkout_reference;
  };
  const sans = await acheterPayer({ email: "sans@rappel.fr" });
  assert.ok(!emails.at(-1).html.includes("/api/rappel"), "pas de rappel sans demande");
  const avec = await acheterPayer({ email: "avec@rappel.fr", rappel: true, langue: "nl" });
  const lien = `${B}/api/rappel?ref=${avec}`;
  assert.ok(emails.at(-1).html.includes(lien), "lien d'annulation dans l'e-mail de livraison");
  const annule = await acheterPayer({ email: "annule@rappel.fr", rappel: true });
  assert.equal((await magasin("rappels").list()).blobs.length, 2);
  const pageAnnul = await (await rappel(get(`/api/rappel?ref=${annule}`))).text();
  assert.match(pageAnnul, /method="post"/);
  assert.ok(await magasin("rappels").get(annule), "ouvrir le lien n'annule rien (robots des messageries)");
  await rappel(new Request(B + "/api/rappel", { method: "POST", body: `ref=${annule}`, headers: { "Content-Type": "application/x-www-form-urlencoded" } }));
  assert.equal(await magasin("rappels").get(annule), null, "annulé : adresse effacée");
  assert.equal(await envoyerRappelsDus(B, Date.now() + 300 * 86400000), 0, "pas avant 11 mois");
  assert.equal(await envoyerRappelsDus(B, Date.now() + 331 * 86400000), 1);
  const mail = emails.at(-1);
  assert.deepEqual(mail.to, ["avec@rappel.fr"]);
  assert.match(mail.subject, /Herinnering/);
  assert.equal((await magasin("rappels").list()).blobs.length, 0, "adresse effacée après l'unique rappel");
  for (const r of [sans, avec, annule]) await commandes().delete(r); // n'influence pas le test de la purge
});

console.log("Envoi par e-mail à l'entreprise :");
await etape("refusé pour un préavis de location, sans adresse de l'entreprise ou sans autorisation", async () => {
  const bail = PAR_ID["be-renon-bail"];
  assert.equal(bail.email, false);
  assert.equal(PAR_ID["be-telecom"].email, true);
  const n = paiements.size;
  const r = await acheter(post("/api/acheter", { type: bail.id, donnees: remplir(bail), email: "a@b.be", accord: true,
    envoi: "email", email_dest: "proprio@exemple.be", mandat: true }));
  assert.equal(r.status, 400);
  assert.match((await r.json()).erreur, /recommandé/);
  const mt = PAR_ID["be-telecom"];
  const base = { type: mt.id, donnees: remplir(mt), email: "a@b.be", accord: true, envoi: "email" };
  assert.equal((await acheter(post("/api/acheter", { ...base, email_dest: "pas-une-adresse", mandat: true }))).status, 400);
  assert.equal((await acheter(post("/api/acheter", { ...base, email_dest: "opzeg@telco.be" }))).status, 400);
  assert.equal(paiements.size, n, "aucun paiement créé");
});

let refE, chkE;
await etape("paiement au prix de l'option, lettre envoyée à l'entreprise au nom du client", async () => {
  const mt = PAR_ID["be-telecom"];
  const r = await acheter(post("/api/acheter", { type: mt.id, donnees: { ...remplir(mt), prenom: "Marie", nom: "Peeters" },
    email: "Marie@Exemple.be", accord: true, langue: "fr", langue_lettre: "fr",
    envoi: "email", email_dest: " Resiliation@Telco.be ", mandat: true }));
  assert.equal(r.status, 200);
  chkE = (await r.json()).url.split("/").pop();
  assert.equal(paiements.get(chkE).amount, PRIX_ENVOI_EMAIL);
  refE = paiements.get(chkE).checkout_reference;
  const n = emails.length;
  prochainEtat = { status: "PAID" };
  await webhook(post("/api/sumup-webhook", { event_type: "CHECKOUT_STATUS_CHANGED", id: chkE }));
  await commande(get(`/api/commande?ref=${refE}`)); // la page revérifie en même temps : pas de doublon
  const nouveaux = emails.slice(n);
  assert.equal(nouveaux.length, 2, "un e-mail à l'entreprise, un au client");
  const [entreprise, preuve] = nouveaux;
  assert.deepEqual(entreprise.to, ["resiliation@telco.be"]);
  assert.equal(entreprise.reply_to, "marie@exemple.be", "l'entreprise répond directement au client");
  assert.match(entreprise.subject, /Marie Peeters/);
  assert.match(entreprise.html, /au nom et à la demande de Marie Peeters/);
  assert.ok(!entreprise.html.includes("masque"), "lettre complète dans l'e-mail");
  assert.equal(entreprise.attachments[0].filename, "lettre-be-telecom.pdf");
  assert.equal(Buffer.from(entreprise.attachments[0].content, "base64").subarray(0, 5).toString(), "%PDF-");
  assert.equal(entreprise.cle, `${refE}-entreprise`);
  assert.deepEqual(preuve.to, ["marie@exemple.be"]);
  assert.match(preuve.subject, /Preuve d'envoi/);
  assert.ok(preuve.html.includes(entreprise.id), "numéro d'envoi dans la preuve");
  assert.ok(preuve.html.includes("resiliation@telco.be"));
  assert.equal(preuve.attachments.length, 1);
});

await etape("la lettre envoyée porte la mention « transmise par courrier électronique »", async () => {
  const { lettreDe } = await import("../netlify/functions/_lib/commandes.mjs");
  const cmd = await commandes().get(refE, { type: "json" });
  assert.equal(lettreDe(cmd).envoi, "Lettre transmise par courrier électronique");
  assert.equal((await telecharger(get(`/api/telecharger?ref=${refE}`))).status, 200);
});

await etape("page de commande : envoyé, puis remise confirmée par Resend", async () => {
  let res = await (await commande(get(`/api/commande?ref=${refE}`))).json();
  assert.equal(res.envoi.etat, "en_cours");
  assert.equal(res.envoi.destinataire, "resiliation@telco.be");
  assert.ok(res.envoi.envoye_le && res.envoi.numero);
  assert.equal(res.email_envoye, true);
  etatsResend[res.envoi.numero] = "delivered";
  res = await (await commande(get(`/api/commande?ref=${refE}`))).json();
  assert.equal(res.envoi.etat, "remis");
  assert.ok(res.envoi.remis_le);
});

await etape("Resend en panne : 3 essais, puis le client reçoit le lien de téléchargement", async () => {
  const mt = PAR_ID["nl-telecom"];
  const r = await acheter(post("/api/acheter", { type: mt.id, donnees: remplir(mt), email: "jan@voorbeeld.nl", accord: true,
    langue: "nl", envoi: "email", email_dest: "opzeggen@telco.nl", mandat: true }));
  const id = (await r.json()).url.split("/").pop();
  const ref3 = paiements.get(id).checkout_reference;
  resendEnPanne = true;
  prochainEtat = { status: "PAID" };
  for (let i = 0; i < 3; i++) await commande(get(`/api/commande?ref=${ref3}`));
  resendEnPanne = false;
  const n = emails.length;
  const res = await (await commande(get(`/api/commande?ref=${ref3}&langue=nl`))).json();
  assert.equal(res.envoi.etat, "echec");
  assert.equal(emails.length, n + 1);
  assert.deepEqual(emails.at(-1).to, ["jan@voorbeeld.nl"], "seulement le lien au client, rien à l'entreprise");
  assert.match(emails.at(-1).subject, /Je brief is klaar/);
});

console.log("Lecture de facture :");
const { default: lireFactureApi } = await import("../netlify/functions/lire-facture.mjs");
const envoiFacture = (corps, ip = "203.0.113.7") => lireFactureApi(post("/api/lire-facture", corps), { ip });
const PHOTO = Buffer.from("faux jpeg").toString("base64");
await etape("la lecture est annoncée comme active ; les mauvais fichiers sont refusés sans appeler l'IA", async () => {
  assert.deepEqual(await (await lireFactureApi(get("/api/lire-facture"), {})).json(), { actif: true });
  assert.equal((await envoiFacture({ type: "be-telecom", fichier: { media_type: "image/heic", data: PHOTO } })).status, 400);
  assert.equal((await envoiFacture({ type: "be-telecom", fichier: { media_type: "image/jpeg", data: "pas du base64 !" } })).status, 400);
  assert.equal((await envoiFacture({ type: "x", fichier: { media_type: "image/jpeg", data: PHOTO } })).status, 400);
  assert.equal(appelsIa.length, 0);
});
await etape("une facture belge remplit le formulaire ; les valeurs douteuses sont écartées", async () => {
  reponseIa = { json: { reconnu: true, civilite: "Madame", prenom: "Marie", nom: "Peeters", adresse: "Rue Haute 12", cp: "1000",
    ville: "Bruxelles", organisme: "Telenet", org_adresse: "Liersesteenweg 4", org_cp: "2800", org_ville: "Mechelen",
    service: "pas-une-option", num_client: "  123 456 789 ", num_ligne: "", date_debut: "2024-02-30", date_effet: "",
    org_email: "Opzeg@Telenet.be" } };
  const r = await envoiFacture({ type: "be-telecom", langue: "fr", fichier: { media_type: "image/jpeg", data: PHOTO } });
  assert.equal(r.status, 200);
  const { valeurs, reconnu } = await r.json();
  assert.equal(reconnu, true);
  assert.equal(valeurs.prenom, "Marie");
  assert.equal(valeurs.org_ville, "Mechelen");
  assert.equal(valeurs.num_client, "123 456 789");
  assert.equal(valeurs.org_email, "opzeg@telenet.be");
  assert.ok(!("service" in valeurs), "option inconnue écartée");
  assert.ok(!("date_debut" in valeurs), "date impossible écartée");
  assert.ok(!("num_ligne" in valeurs), "champ vide non renvoyé");
  const appel = appelsIa.at(-1);
  assert.equal(appel.model, "claude-opus-5-5");
  assert.equal(appel.fallbacks, "default");
  assert.equal(appel.messages[0].content[0].type, "image");
  const schema = appel.output_config.format.schema;
  assert.equal(schema.additionalProperties, false);
  assert.ok(schema.properties.num_client && schema.properties.org_email && !schema.properties.lieu);
  assert.ok(schema.properties.civilite.enum.includes("Monsieur"));
});
await etape("un PDF est envoyé comme document ; un document illisible est signalé", async () => {
  reponseIa = { json: { reconnu: false } };
  const r = await envoiFacture({ type: "nl-energie", langue: "nl", fichier: { media_type: "application/pdf", data: PHOTO } });
  assert.equal(r.status, 422);
  assert.match((await r.json()).erreur, /factuur|document/i);
  assert.equal(appelsIa.at(-1).messages[0].content[0].type, "document");
});
await etape("refus de l'IA : message d'erreur, pas de plantage", async () => {
  reponseIa = { json: {}, stop: "refusal" };
  const r = await envoiFacture({ type: "be-telecom", fichier: { media_type: "image/png", data: PHOTO } }, "198.51.100.1");
  assert.equal(r.status, 502);
  reponseIa = { json: {} };
});
await etape("pas plus de 6 lectures par heure pour un même visiteur", async () => {
  const ip = "192.0.2.50";
  reponseIa = { json: { reconnu: true, nom: "X" } };
  for (let i = 0; i < 6; i++) assert.equal((await envoiFacture({ type: "be-telecom", fichier: { media_type: "image/png", data: PHOTO } }, ip)).status, 200);
  assert.equal((await envoiFacture({ type: "be-telecom", fichier: { media_type: "image/png", data: PHOTO } }, ip)).status, 429);
  const cles = (await (await import("../netlify/functions/_lib/stockage.mjs")).magasin("limites").list()).blobs.map((b) => b.key);
  assert.ok(!cles.some((k) => k.includes(ip)), "l'adresse IP n'est pas stockée en clair");
});

console.log("Mesure d'audience :");
await etape("statistiques : comptage sans donnée personnelle, accès protégé par mot de passe", async () => {
  const { default: stat } = await import("../netlify/functions/stat.mjs");
  const { default: stats } = await import("../netlify/functions/stats.mjs");
  const { magasin } = await import("../netlify/functions/_lib/stockage.mjs");
  const envoyer = (corps) => stat(new Request(B + "/api/stat", { method: "POST", body: JSON.stringify(corps) }));
  assert.equal((await envoyer({ e: "vue", p: "/be-fr/lettres/be-telecom.html", s: "www.google.com" })).status, 204);
  await envoyer({ e: "vue", p: "/", s: "" });
  await envoyer({ e: "remplissage", p: "/be-fr/lettres/be-telecom.html" });
  await envoyer({ e: "inconnu", p: "/" });                       // ignoré
  await envoyer({ e: "paiement", p: "/x" });                     // seul le serveur compte les paiements
  await envoyer({ e: "vue", p: "javascript:alert(1)", s: "<b>" }); // compté, mais sans les valeurs suspectes
  assert.equal((await stat(new Request(B + "/api/stat", { method: "POST", body: "x".repeat(700) }))).status, 413);
  const brut = await Promise.all((await magasin("stats").list()).blobs.map(async (b) => JSON.parse(await magasin("stats").get(b.key))));
  assert.ok(brut.every((v) => Object.keys(v).join() === "e,p,s"), "rien d'autre que l'événement, la page et le site d'origine");
  const demander = (cle) => stats(new Request(B + "/api/stats", { headers: { Authorization: `Bearer ${cle}` } }));
  delete process.env.STATS_CLE;
  assert.equal((await demander("")).status, 401, "fermé tant qu'aucun mot de passe n'est défini");
  process.env.STATS_CLE = "un-mot-de-passe-long";
  assert.equal((await demander("faux")).status, 401);
  const d = await (await demander("un-mot-de-passe-long")).json();
  assert.ok(d.total.vue >= 3 && d.total.remplissage === 1, JSON.stringify(d.total));
  assert.ok(d.total.paiement >= 1, "le paiement de la commande de test est compté");
  assert.deepEqual(d.sources, [["www.google.com", 1]]);
});

console.log("Données personnelles :");
await etape("purge : commandes payées effacées après 30 jours, impayées après 2 jours", async () => {
  const store = commandes();
  const avant = (await store.list()).blobs.length;
  assert.equal(await purger(Date.now() + 1 * 86400000), 0);
  assert.equal(await purger(Date.now() + 3 * 86400000), avant - 4, "impayées effacées");
  assert.ok(await store.get(ref, { type: "json" }), "la commande payée reste");
  assert.equal(await purger(Date.now() + 31 * 86400000), 4);
  assert.equal((await store.list()).blobs.length, 0);
  const { magasin } = await import("../netlify/functions/_lib/stockage.mjs");
  assert.equal((await magasin("limites").list()).blobs.length, 0, "compteurs de lecture de factures effacés");
  assert.ok((await magasin("stats").list()).blobs.length > 0, "statistiques gardées 90 jours");
  await purger(Date.now() + 91 * 86400000);
  assert.equal((await magasin("stats").list()).blobs.length, 0, "statistiques effacées après 90 jours");
});

console.log(`\n${ok} vérifications réussies.`);
