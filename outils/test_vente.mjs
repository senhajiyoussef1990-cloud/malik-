// Test du parcours d'achat complet, sans vrai paiement : SumUp et Resend sont simulés,
// le stockage est en mémoire.  Usage : npm test
import assert from "node:assert/strict";

globalThis.__STOCKAGE_TEST__ = {};
Object.assign(process.env, {
  SUMUP_API_KEY: "cle-de-test", SUMUP_MERCHANT_CODE: "MTEST123", URL: "https://boutique.test",
  RESEND_API_KEY: "cle-resend-test", EMAIL_FROM: "Plume & Planning <commandes@boutique.test>",
});

// ---- Faux SumUp + faux Resend
const paiements = new Map();
const emails = [];
let prochainEtat = null; // { status, amount? } appliqué à la prochaine lecture
globalThis.fetch = async (url, opts = {}) => {
  const u = String(url);
  const rep = (corps, status = 200) => new Response(JSON.stringify(corps), { status });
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
  if (u === "https://api.resend.com/emails") { emails.push(JSON.parse(opts.body)); return rep({ id: "e1" }); }
  throw new Error("URL inattendue : " + u);
};

const { default: acheter } = await import("../netlify/functions/acheter.mjs");
const { default: commande } = await import("../netlify/functions/commande.mjs");
const { default: webhook } = await import("../netlify/functions/sumup-webhook.mjs");
const { default: telecharger } = await import("../netlify/functions/telecharger.mjs");
const { fichiers } = await import("../netlify/functions/_lib/stockage.mjs");

const B = "https://boutique.test";
const post = (chemin, corps) => new Request(B + chemin, {
  method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(corps),
});
const get = (chemin) => new Request(B + chemin);
let ok = 0;
const etape = async (nom, fn) => { await fn(); ok++; console.log("  ✔", nom); };

await fichiers().set("pack-complet.pdf", new TextEncoder().encode("%PDF imprimable"));
await fichiers().set("pack-complet-tablette.pdf", new TextEncoder().encode("%PDF tablette"));

console.log("Parcours d'achat :");
await etape("refuse un produit inconnu, un e-mail invalide ou l'absence d'accord", async () => {
  assert.equal((await acheter(post("/api/acheter", { produit: "x", email: "a@b.fr", accord: true }))).status, 400);
  assert.equal((await acheter(post("/api/acheter", { produit: "pack-complet", email: "pasunemail", accord: true }))).status, 400);
  assert.equal((await acheter(post("/api/acheter", { produit: "pack-complet", email: "a@b.fr" }))).status, 400);
  assert.equal((await acheter(get("/api/acheter"))).status, 405);
});

let ref, idPaiement;
await etape("crée un paiement SumUp au prix du catalogue (jamais celui du navigateur)", async () => {
  const r = await acheter(post("/api/acheter", { produit: "pack-complet", email: "Client@Exemple.fr", accord: true, prix: 0.01 }));
  assert.equal(r.status, 200);
  const d = await r.json();
  assert.match(d.url, /^https:\/\/checkout\.sumup\.com\/pay\//);
  const p = [...paiements.values()].at(-1);
  idPaiement = p.id; ref = p.checkout_reference;
  assert.equal(p.amount, 12.9);
  assert.equal(p.currency, "EUR");
  assert.equal(p.merchant_code, "MTEST123");
  assert.deepEqual(p.hosted_checkout, { enabled: true });
  assert.equal(p.redirect_url, `${B}/commande.html?ref=${ref}`);
  assert.equal(p.return_url, `${B}/api/sumup-webhook`);
});

await etape("avant paiement : commande en attente, téléchargement refusé", async () => {
  const d = await (await commande(get(`/api/commande?ref=${ref}`))).json();
  assert.equal(d.statut, "en_attente");
  assert.equal((await telecharger(get(`/api/telecharger?ref=${ref}&version=imprimable`))).status, 404);
});

await etape("ignore un paiement « PAID » d'un mauvais montant", async () => {
  prochainEtat = { status: "PAID", amount: 1.0 };
  const d = await (await commande(get(`/api/commande?ref=${ref}`))).json();
  assert.equal(d.statut, "en_attente");
  paiements.get(idPaiement).amount = 12.9;
  paiements.get(idPaiement).status = "PENDING";
});

await etape("notification SumUp non reconnue : ignorée sans erreur", async () => {
  assert.equal((await webhook(post("/api/sumup-webhook", { event_type: "AUTRE", id: idPaiement }))).status, 204);
  assert.equal(emails.length, 0);
});

await etape("notification SumUp « payé » : commande validée, e-mail de livraison envoyé", async () => {
  prochainEtat = { status: "PAID", transaction_code: "TX123" };
  const r = await webhook(post("/api/sumup-webhook", { event_type: "CHECKOUT_STATUS_CHANGED", id: idPaiement }));
  assert.equal(r.status, 204);
  assert.equal(emails.length, 1);
  assert.deepEqual(emails[0].to, ["client@exemple.fr"]);
  assert.ok(emails[0].html.includes(`${B}/commande.html?ref=${ref}`));
});

await etape("page de commande : 2 liens, pas de second e-mail", async () => {
  const d = await (await commande(get(`/api/commande?ref=${ref}`))).json();
  assert.equal(d.statut, "payee");
  assert.equal(d.liens.length, 2);
  assert.equal(d.email, "c•••@exemple.fr");
  assert.equal(emails.length, 1);
});

await etape("téléchargement des deux versions", async () => {
  const r1 = await telecharger(get(`/api/telecharger?ref=${ref}&version=imprimable`));
  assert.equal(r1.status, 200);
  assert.equal(r1.headers.get("Content-Type"), "application/pdf");
  assert.equal(await r1.text(), "%PDF imprimable");
  const r2 = await telecharger(get(`/api/telecharger?ref=${ref}&version=tablette`));
  assert.equal(await r2.text(), "%PDF tablette");
  assert.equal((await telecharger(get(`/api/telecharger?ref=${ref}&version=autre`))).status, 400);
});

await etape("refuse les références inventées", async () => {
  assert.equal((await commande(get("/api/commande?ref=../../secret"))).status, 404);
  assert.equal((await telecharger(get("/api/telecharger?ref=00000000-0000-0000-0000-000000000000&version=imprimable"))).status, 404);
});

await etape("limite le nombre de téléchargements", async () => {
  for (let i = 0; i < 28; i++) await telecharger(get(`/api/telecharger?ref=${ref}&version=imprimable`));
  assert.equal((await telecharger(get(`/api/telecharger?ref=${ref}&version=imprimable`))).status, 429);
});

await etape("paiement échoué : la page l'indique", async () => {
  const r = await acheter(post("/api/acheter", { produit: "planner-repas", email: "b@exemple.fr", accord: true }));
  assert.equal(r.status, 200);
  const p = [...paiements.values()].at(-1);
  assert.equal(p.amount, 3.9);
  prochainEtat = { status: "FAILED" };
  const d = await (await commande(get(`/api/commande?ref=${p.checkout_reference}`))).json();
  assert.equal(d.statut, "echec");
});

console.log(`\n${ok} étapes réussies.`);
