// Modèles de lettres pour les PAYS-BAS : les lettres sont rédigées en néerlandais.
// Droit néerlandais (Burgerlijk Wetboek, Telecommunicatiewet, Elektriciteitswet/Gaswet,
// Wet goed verhuurderschap). Les règles décrites sans numéro d'article le sont volontairement.
// À faire relire par un professionnel du droit néerlandais.
//
// Les libellés du formulaire et les conseils sont écrits en français et traduits dans
// traductions.mjs ; le texte de la lettre est écrit directement en néerlandais.
import {
  avant, dateEn, destinataire, EXPEDITEUR, FIN, J, opt, P, plusJours, plusMois, ref,
} from "./base.mjs";

const de = (iso) => dateEn("nl", iso);
// Aux Pays-Bas, pas d'annuaire gratuit des entreprises : l'adresse se saisit à la main.
const dest = (label, exemple) => destinataire(label, exemple, null);
const bevestiging = P("Graag ontvang ik binnen veertien dagen een schriftelijke bevestiging van deze opzegging, met de datum waarop zij ingaat.");

/** Fin du bail du locataire : préavis d'un mois, qui se termine la veille d'un jour de paiement du loyer (le 1er). */
export function einddatumHuur(dateLettre, souhaitee) {
  const recu = plusJours(dateLettre, 3);
  const min = plusMois(recu, 1);
  const d = new Date(`${min}T00:00:00Z`);
  const premier = d.getUTCDate() === 1 ? min
    : new Date(Date.UTC(d.getUTCFullYear(), d.getUTCMonth() + 1, 1)).toISOString().slice(0, 10);
  let fin = plusJours(premier, -1);
  if (souhaitee && avant(fin, souhaitee)) fin = souhaitee;
  return { recu, fin };
}

export const MODELES_NL = [
  // ================================================================ ABONNEMENTS
  {
    id: "nl-telecom",
    categorie: "Abonnements",
    titre: "Résilier un abonnement internet, télévision ou mobile",
    court: "Internet, télévision, mobile",
    icone: "📡",
    champs: [
      ...EXPEDITEUR,
      ...dest("Opérateur", "Ex. : KPN, Ziggo, Odido, Delta…"),
      { id: "service", label: "Abonnement concerné", type: "select", groupe: "Votre contrat",
        options: opt(["internet", "Internet"], ["tv", "Télévision"], ["mobile", "GSM / mobile"], ["pack", "Pack (plusieurs services)"]) },
      { id: "num_client", label: "Numéro client", requis: true, groupe: "Votre contrat" },
      { id: "num_ligne", label: "Numéro de ligne ou de GSM (facultatif)", groupe: "Votre contrat" },
      { id: "date_debut", label: "Date de début du contrat (facultatif)", type: "date", groupe: "Votre contrat" },
      { id: "date_effet", label: "Date de fin souhaitée (facultatif)", type: "date", groupe: "Votre contrat",
        aide: "Laissez vide pour une résiliation au plus tôt" },
      { id: "materiel", label: "J'ai du matériel à rendre (modem, décodeur)", type: "checkbox", groupe: "Votre contrat", defaut: true },
      ...FIN,
    ],
    objet: () => "Opzegging van mijn abonnement",
    references: (d) => [ref("Klantnummer", d.num_client), ref("Nummer", d.num_ligne)],
    corps: (d) => {
      const service = { internet: "mijn internetabonnement", tv: "mijn televisieabonnement",
        mobile: "mijn mobiele abonnement", pack: "mijn pakket (internet, televisie en/of bellen)" }[d.service || "internet"];
      return [
        P(`Hierbij zeg ik ${service} op (klantnummer ${d.num_client}${d.num_ligne ? `, nummer ${d.num_ligne}` : ""}), `
          + (d.date_effet ? `met ingang van ${de(d.date_effet)}.` : "tegen de eerst mogelijke datum.")),
        J("Na afloop van de eerste contractperiode kan een consument een abonnement op elektronische communicatiediensten op grond van de Telecommunicatiewet op elk moment opzeggen, met een opzegtermijn van ten hoogste één maand en zonder extra kosten."),
        d.materiel ? P("Graag ontvang ik instructies voor het terugsturen van de apparatuur (modem, decoder) die ik van u in gebruik heb.") : null,
        bevestiging,
        P("Ik verzoek u de facturering en eventuele automatische incasso's stop te zetten vanaf de einddatum en mij een eindafrekening te sturen."),
      ];
    },
    alertes: (d, ctx) => avant(ctx.date, plusMois(d.date_debut, 12))
      ? [ctx.u("Votre contrat est peut-être encore dans sa première période (souvent 1 ou 2 ans) : l'opérateur peut alors facturer les mois restants.")]
      : [],
    page: {
      intro: "Vous quittez votre opérateur internet, télé ou mobile aux Pays-Bas ? Après la première période du contrat, vous pouvez résilier à tout moment avec un mois de préavis. Votre lettre en néerlandais en 2 minutes.",
      conseils: [
        ["Vous changez d'opérateur ?", "Pour internet et la télévision, le nouvel opérateur peut souvent résilier l'ancien contrat pour vous (Overstapservice). Pour un mobile, en gardant votre numéro, le nouvel opérateur s'en charge aussi."],
        ["Première période", "Pendant la première période du contrat (souvent 1 ou 2 ans), l'opérateur peut facturer les mois restants. Ensuite, le préavis est d'un mois au maximum."],
        ["Le matériel", "Rendez modem et décodeur selon les instructions de l'opérateur et gardez la preuve de dépôt."],
      ],
    },
  },
  {
    id: "nl-energie",
    categorie: "Abonnements",
    titre: "Résilier son contrat d'électricité ou de gaz",
    court: "Électricité / gaz",
    icone: "💡",
    champs: [
      ...EXPEDITEUR,
      ...dest("Fournisseur d'énergie", "Ex. : Vattenfall, Eneco, Essent, Budget Energie…"),
      { id: "num_client", label: "Numéro client", requis: true, groupe: "Votre contrat" },
      { id: "energie", label: "Contrat concerné", type: "select", groupe: "Votre contrat",
        options: opt(["elec", "Électricité"], ["gaz", "Gaz"], ["les2", "Électricité et gaz"]) },
      { id: "motif", label: "Raison", type: "select", groupe: "Votre contrat",
        options: opt(["demenagement", "Je déménage"], ["autre", "Je résilie sans déménager"]) },
      { id: "adresse_logement", label: "Adresse du logement concerné", groupe: "Votre contrat", aide: "Si différente de votre adresse actuelle" },
      { id: "ean", label: "Code EAN (facultatif)", groupe: "Votre contrat", aide: "Sur votre facture" },
      { id: "date_effet", label: "Date de résiliation souhaitée", type: "date", requis: true, groupe: "Votre contrat" },
      { id: "index", label: "Relevé des compteurs (facultatif)", groupe: "Votre contrat", aide: "Index relevés le jour du départ" },
      ...FIN,
    ],
    objet: () => "Opzegging van mijn energiecontract",
    references: (d) => [ref("Klantnummer", d.num_client), ref("EAN-code", d.ean)],
    corps: (d) => {
      const e = { elec: "elektriciteit", gaz: "gas", les2: "elektriciteit en gas" }[d.energie || "elec"];
      return [
        P(`Hierbij zeg ik mijn contract voor de levering van ${e}${d.adresse_logement ? ` op het adres ${d.adresse_logement}` : ""} op, met ingang van ${de(d.date_effet)}.`),
        d.motif === "demenagement" ? P("Ik verhuis en verlaat deze woning op die datum.") : null,
        J("Op grond van de Elektriciteitswet 1998 en de Gaswet kan ik als kleinverbruiker mijn leveringsovereenkomst opzeggen met een opzegtermijn van ten hoogste dertig dagen. Een contract voor onbepaalde tijd kan kosteloos worden opgezegd; voor een contract voor bepaalde tijd mag hooguit de wettelijk toegestane opzegvergoeding in rekening worden gebracht."),
        d.index ? P(`Meterstanden: ${d.index}.`) : null,
        P("Graag ontvang ik een bevestiging van deze opzegging en de eindafrekening. Ik verzoek u de automatische incasso na de eindafrekening stop te zetten."),
      ];
    },
    alertes: (d, ctx) => d.motif !== "demenagement" && avant(d.date_effet, plusJours(ctx.date, 30))
      ? [ctx.u("Le préavis peut aller jusqu'à 30 jours : la date choisie est peut-être trop proche (au plus tôt vers le {date}).", { date: ctx.du(plusJours(ctx.date, 33)) })]
      : [],
    page: {
      intro: "Vous déménagez ou vous arrêtez un contrat d'énergie aux Pays-Bas ? Le préavis est de 30 jours au maximum. Générez votre lettre en néerlandais.",
      conseils: [
        ["Vous changez de fournisseur ?", "Inutile d'écrire : le nouveau fournisseur s'occupe de résilier l'ancien contrat."],
        ["Contrat à durée fixe", "Pour un contrat à prix fixe résilié avant la fin, le fournisseur peut demander une indemnité de résiliation (opzegvergoeding), plafonnée par la loi. Un contrat à prix variable se résilie sans frais."],
        ["Relevez vos compteurs", "Le jour du départ, photographiez vos compteurs : cela évite de payer la consommation du prochain occupant."],
      ],
    },
  },
  {
    id: "nl-sportschool",
    categorie: "Abonnements",
    titre: "Résilier son abonnement à une salle de sport",
    court: "Salle de sport",
    icone: "🏋️",
    champs: [
      ...EXPEDITEUR,
      ...dest("Salle de sport / club", "Ex. : Basic-Fit, SportCity, Anytime Fitness…"),
      { id: "num_adherent", label: "Numéro de membre", groupe: "Votre contrat" },
      { id: "motif", label: "Motif", type: "select", groupe: "Votre contrat",
        options: opt(["echeance", "À l'échéance de mon abonnement"], ["demenagement", "Déménagement"], ["sante", "Raison de santé (certificat médical)"]) },
      { id: "date_debut", label: "Date de début du contrat (facultatif)", type: "date", groupe: "Votre contrat" },
      ...FIN,
    ],
    objet: () => "Opzegging van mijn lidmaatschap",
    references: (d) => [ref("Lidnummer", d.num_adherent)],
    corps: (d) => [
      P(`Hierbij zeg ik mijn lidmaatschap${d.num_adherent ? ` (lidnummer ${d.num_adherent})` : ""} op tegen de eerst mogelijke datum.`),
      d.motif === "demenagement" ? P("De reden is mijn verhuizing, waardoor ik geen gebruik meer kan maken van uw vestiging. Een bewijs van mijn nieuwe adres kan ik op verzoek toesturen.") : null,
      d.motif === "sante" ? P("De reden is mijn gezondheid: om medische redenen kan ik niet meer sporten. Een medische verklaring kan ik op verzoek toesturen.") : null,
      J("Een abonnement dat na de eerste contractperiode stilzwijgend is verlengd, kan ik op grond van het Burgerlijk Wetboek op elk moment opzeggen met een opzegtermijn van ten hoogste één maand."),
      bevestiging,
      P("Ik verzoek u na de einddatum geen bedragen meer van mijn rekening af te schrijven."),
    ],
    alertes: (d, ctx) => avant(ctx.date, plusMois(d.date_debut, 12))
      ? [ctx.u("Votre abonnement est peut-être encore dans sa première période : sauf motif sérieux, la résiliation prend effet à la fin de cette période.")]
      : [],
    page: {
      intro: "Vous voulez quitter votre salle de sport aux Pays-Bas ? Après la première période, un abonnement prolongé se résilie à tout moment avec un mois de préavis. Votre lettre en néerlandais.",
      conseils: [
        ["La règle", "Après la première période, un abonnement prolongé automatiquement se résilie à tout moment, avec un préavis d'un mois au maximum."],
        ["Motif sérieux", "Un déménagement ou un problème de santé durable justifie en général une résiliation anticipée : joignez une preuve."],
        ["Lisez vos conditions", "Le préavis et la façon de résilier figurent dans vos conditions générales. Certaines chaînes permettent aussi de résilier en ligne."],
      ],
    },
  },
  {
    id: "nl-abonnement",
    categorie: "Abonnements",
    titre: "Résilier un abonnement reconduit automatiquement",
    court: "Magazine, streaming, logiciel…",
    icone: "🔁",
    champs: [
      ...EXPEDITEUR,
      ...dest("Société", "Nom de l'entreprise"),
      { id: "abonnement", label: "Nom de l'abonnement", requis: true, groupe: "Votre contrat", aide: "Ex. : abonnement magazine, service en ligne…" },
      { id: "num_client", label: "Numéro d'abonné / client", groupe: "Votre contrat" },
      { id: "date_debut", label: "Date de début du contrat (facultatif)", type: "date", groupe: "Votre contrat" },
      ...FIN,
    ],
    objet: (d) => `Opzegging van mijn abonnement: ${d.abonnement}`,
    references: (d) => [ref("Klantnummer", d.num_client)],
    corps: (d) => [
      P(`Hierbij zeg ik mijn abonnement „${d.abonnement}”${d.num_client ? ` (klantnummer ${d.num_client})` : ""} op tegen de eerst mogelijke datum.`),
      J("Een abonnement dat na de eerste contractperiode stilzwijgend is verlengd, kan ik op grond van het Burgerlijk Wetboek op elk moment opzeggen met een opzegtermijn van ten hoogste één maand."),
      bevestiging,
      P("Ik verzoek u na de einddatum geen bedragen meer in rekening te brengen en te veel betaalde bedragen terug te storten."),
    ],
    alertes: (d, ctx) => avant(ctx.date, plusMois(d.date_debut, 12))
      ? [ctx.u("Votre abonnement est peut-être encore dans sa première période : sauf motif sérieux, la résiliation prend effet à la fin de cette période.")]
      : [],
    page: {
      intro: "Magazine, streaming, logiciel ou club aux Pays-Bas : après la première période, un abonnement reconduit se résilie à tout moment avec un mois de préavis. Votre lettre en néerlandais.",
      conseils: [
        ["La règle", "Après la première période, un abonnement prolongé automatiquement se résilie à tout moment, avec un préavis d'un mois au maximum."],
        ["Abonnement souscrit en ligne ?", "Un abonnement conclu en ligne doit aussi pouvoir se résilier en ligne, facilement."],
        ["Gardez les preuves", "Confirmation de résiliation, accusé de réception, relevés bancaires."],
      ],
    },
  },

  // ================================================================ ASSURANCES
  {
    id: "nl-verzekering",
    categorie: "Assurances",
    titre: "Résilier son assurance après la première année",
    court: "Assurance (auto, habitation, responsabilité…)",
    icone: "📅",
    champs: [
      ...EXPEDITEUR,
      ...dest("Assureur", "Ex. : Centraal Beheer, Interpolis, FBTO, ANWB…"),
      { id: "num_contrat", label: "Numéro de contrat (police)", requis: true, groupe: "Votre contrat" },
      { id: "type_contrat", label: "Type d'assurance (facultatif)", groupe: "Votre contrat", aide: "Ex. : auto, habitation, responsabilité civile…" },
      { id: "date_souscription", label: "Date de souscription", type: "date", groupe: "Votre contrat" },
      ...FIN,
    ],
    objet: (d) => `Opzegging van mijn verzekering${d.type_contrat ? ` (${d.type_contrat})` : ""}`,
    references: (d) => [ref("Polisnummer", d.num_contrat)],
    corps: (d) => [
      P(`Hierbij zeg ik mijn verzekering met polisnummer ${d.num_contrat}${d.type_contrat ? ` (${d.type_contrat})` : ""} op tegen de eerst mogelijke datum.`),
      J("Een verzekering die na het eerste contractjaar stilzwijgend is verlengd, kan ik op grond van het Burgerlijk Wetboek op elk moment opzeggen met een opzegtermijn van ten hoogste één maand."),
      P("Ik verzoek u de premie na de einddatum niet meer te innen en de te veel betaalde premie aan mij terug te betalen."),
      bevestiging,
    ],
    alertes: (d, ctx) => avant(ctx.date, plusMois(d.date_souscription, 12))
      ? [ctx.u("Votre contrat a moins d'un an : la résiliation à tout moment n'est possible qu'après la première année. Avant, résiliez pour la date d'échéance.")]
      : [],
    page: {
      intro: "Aux Pays-Bas, une assurance prolongée après la première année se résilie à tout moment avec un mois de préavis : auto, habitation, responsabilité civile… Votre lettre en néerlandais.",
      conseils: [
        ["La règle", "Après la première année, résiliation à tout moment, avec un préavis d'un mois au maximum. La prime payée en trop vous est remboursée."],
        ["Assurance santé (zorgverzekering)", "Elle se change en fin d'année : souscrivez la nouvelle avant le 1er janvier, le nouvel assureur résilie l'ancienne pour vous."],
        ["Assurance obligatoire", "Pour l'assurance auto (WA), vérifiez d'être assuré ailleurs avant la fin de l'ancien contrat."],
      ],
    },
  },

  // ================================================================ LOGEMENT
  {
    id: "nl-huur-opzeggen",
    categorie: "Logement",
    titre: "Résilier son bail (préavis du locataire)",
    court: "Préavis de départ du logement",
    icone: "🏠",
    champs: [
      ...EXPEDITEUR,
      ...dest("Propriétaire ou agence", "Nom du bailleur ou de l'agence qui gère le logement"),
      { id: "adresse_logement", label: "Adresse du logement que vous quittez", requis: true, groupe: "Votre location" },
      { id: "date_fin", label: "Date de fin souhaitée (facultatif)", type: "date", groupe: "Votre location",
        aide: "Laissez vide pour partir au plus tôt" },
      ...FIN,
    ],
    objet: () => "Opzegging huurovereenkomst",
    references: (d) => [ref("Woning", d.adresse_logement)],
    corps: (d, ctx) => {
      const { fin } = einddatumHuur(ctx.date, d.date_fin);
      return [
        P(`Hierbij zeg ik de huurovereenkomst op van de woning aan ${d.adresse_logement}, met ingang van ${de(fin)}.`),
        J("Op grond van artikel 7:271 van het Burgerlijk Wetboek is de opzegtermijn voor de huurder gelijk aan de termijn waarop de huur wordt betaald, met een minimum van één maand en een maximum van drie maanden."),
        P("Graag maak ik met u een afspraak voor een voorinspectie en voor de eindinspectie en de overdracht van de sleutels."),
        P("Ik verzoek u de waarborgsom na het einde van de huur terug te storten op mijn rekening."),
        bevestiging,
      ];
    },
    infos: (d, ctx) => {
      const { recu, fin } = einddatumHuur(ctx.date, d.date_fin);
      return [ctx.u("Préavis de {mois} mois. Si votre propriétaire reçoit la lettre vers le {recu}, votre bail prendra fin vers le {fin}.", { mois: 1, recu: ctx.du(recu), fin: ctx.du(fin) })];
    },
    page: {
      intro: "Vous quittez votre logement aux Pays-Bas ? Le préavis du locataire est en général d'un mois et se termine la veille d'un jour de paiement du loyer. La lettre calcule la date de fin.",
      conseils: [
        ["Délai", "Le préavis est égal à la période de paiement du loyer (un mois en général), avec un minimum d'un mois et un maximum de trois."],
        ["Comment l'envoyer", "Par lettre recommandée (aangetekend), de préférence. Gardez la preuve de dépôt."],
        ["Plusieurs locataires", "Si vous êtes plusieurs à avoir signé le bail, chacun doit signer le renon."],
      ],
    },
  },
  {
    id: "nl-borg",
    categorie: "Logement",
    titre: "Récupérer sa caution (waarborgsom)",
    court: "Récupérer sa caution",
    icone: "💶",
    champs: [
      ...EXPEDITEUR.map((c) => (c.id === "adresse" ? { ...c, aide: "Votre NOUVELLE adresse" } : c)),
      ...dest("Propriétaire ou agence", "Nom du bailleur ou de l'agence"),
      { id: "adresse_logement", label: "Adresse du logement quitté", requis: true, groupe: "Le logement" },
      { id: "date_cles", label: "Date de remise des clés", type: "date", requis: true, groupe: "Le logement" },
      { id: "montant", label: "Montant de la caution (€)", requis: true, max: 12, groupe: "Le logement" },
      { id: "conforme", label: "État des lieux de sortie", type: "select", groupe: "Le logement",
        options: opt(["oui", "Sans dégâts constatés"], ["non", "Avec des remarques"]) },
      { id: "iban", label: "IBAN pour le remboursement", requis: true, max: 40, groupe: "Le logement" },
      ...FIN,
    ],
    objet: () => "Terugbetaling van mijn waarborgsom",
    references: (d) => [ref("Woning", d.adresse_logement)],
    corps: (d) => {
      const limite = plusJours(d.date_cles, d.conforme === "non" ? 30 : 14);
      return [
        P(`Op ${de(d.date_cles)} is de huur van de woning aan ${d.adresse_logement} geëindigd en heb ik de sleutels overgedragen. ${d.conforme === "non"
          ? "Bij de eindinspectie zijn opmerkingen gemaakt; ik verzoek u eventuele kosten met bewijsstukken te onderbouwen."
          : "Bij de eindinspectie is geen schade vastgesteld."}`),
        J(`Op grond van de Wet goed verhuurderschap moet de verhuurder de waarborgsom binnen veertien dagen na het einde van de huur terugbetalen, of binnen dertig dagen als hij een deel inhoudt voor aangetoonde schade. De uiterste datum is in mijn geval ${de(limite)}.`),
        P(`Ik verzoek u daarom de waarborgsom van € ${d.montant} uiterlijk op die datum over te maken op rekeningnummer ${d.iban}, ten name van ${[d.prenom, d.nom].filter(Boolean).join(" ")}.`),
        J("Als de betaling uitblijft, behoud ik mij het recht voor de Huurcommissie of de kantonrechter in te schakelen."),
      ];
    },
    infos: (d, ctx) => {
      const limite = plusJours(d.date_cles, d.conforme === "non" ? 30 : 14);
      return limite ? [ctx.u("Date limite de restitution : {date}.", { date: ctx.du(limite) })] : [];
    },
    page: {
      intro: "Votre ancien propriétaire aux Pays-Bas tarde à rendre votre caution ? La loi lui donne 14 jours (30 en cas de dégâts). La lettre calcule la date limite.",
      conseils: [
        ["Délais", "14 jours après la fin du bail, ou 30 jours si le propriétaire retient une partie pour des dégâts prouvés."],
        ["Bail ancien", "Ces délais légaux s'appliquent aux baux signés depuis le 1er juillet 2023. Pour un bail plus ancien, votre contrat fait foi."],
        ["Sans réponse ?", "Vous pouvez vous adresser à la Huurcommissie ou au juge cantonal (kantonrechter)."],
      ],
    },
  },

  // ================================================================ ACHATS
  {
    id: "nl-herroeping",
    categorie: "Achats",
    titre: "Se rétracter d'un achat en ligne ou à domicile",
    court: "Rétractation (14 jours)",
    icone: "↩️",
    champs: [
      ...EXPEDITEUR,
      ...dest("Vendeur / société", "Nom du vendeur"),
      { id: "nature", label: "Il s'agit", type: "select", groupe: "Votre achat",
        options: opt(["bien", "D'un produit"], ["service", "D'un service (abonnement, prestation…)"]) },
      { id: "articles", label: "Produit(s) ou service concerné(s)", requis: true, type: "textarea", max: 400, groupe: "Votre achat" },
      { id: "num_commande", label: "Numéro de commande", groupe: "Votre achat" },
      { id: "date_commande", label: "Date de la commande", type: "date", requis: true, groupe: "Votre achat" },
      { id: "date_reception", label: "Date de réception", type: "date", groupe: "Votre achat",
        si: { champ: "nature", valeurs: ["bien"] } },
      ...FIN,
    ],
    objet: (d) => `Herroeping van mijn aankoop${d.num_commande ? ` — bestelnummer ${d.num_commande}` : ""}`,
    references: (d) => [ref("Bestelnummer", d.num_commande)],
    corps: (d) => [
      P(`Hierbij deel ik u mee dat ik gebruikmaak van mijn herroepingsrecht voor de overeenkomst betreffende ${d.nature === "service" ? "de volgende dienst" : "het volgende product"}:`),
      P(d.articles),
      P(`Besteld op ${de(d.date_commande)}${d.nature !== "service" && d.date_reception ? `, ontvangen op ${de(d.date_reception)}` : ""}.`),
      J("Op grond van het Burgerlijk Wetboek heb ik bij een overeenkomst op afstand of buiten de verkoopruimte een bedenktijd van veertien dagen. U bent verplicht alle betalingen, inclusief de oorspronkelijke verzendkosten, uiterlijk binnen veertien dagen na deze herroeping terug te betalen."),
      d.nature !== "service" ? P("Graag ontvang ik instructies voor het terugsturen van het product.") : null,
    ],
    alertes: (d, ctx) => {
      const depart = d.nature === "service" ? d.date_commande : (d.date_reception || d.date_commande);
      const limite = plusJours(depart, 14);
      return limite && avant(limite, ctx.date)
        ? [ctx.u("Le délai de 14 jours semble dépassé (fin le {date}). Il peut être prolongé jusqu'à 12 mois si le vendeur ne vous a pas informé de votre droit de rétractation.", { date: ctx.du(limite) })]
        : [];
    },
    infos: (d, ctx) => {
      const depart = d.nature === "service" ? d.date_commande : (d.date_reception || d.date_commande);
      const limite = plusJours(depart, 14);
      return limite ? [ctx.u("Fin du délai de rétractation : {date}. Envoyez la lettre avant cette date.", { date: ctx.du(limite) })] : [];
    },
    page: {
      intro: "Achat en ligne, par téléphone ou lors d'une visite à domicile aux Pays-Bas : vous avez 14 jours pour changer d'avis. Votre lettre de rétractation en néerlandais.",
      conseils: [
        ["Délai", "14 jours à partir de la réception du produit, ou de la conclusion du contrat pour un service."],
        ["Remboursement", "Sous 14 jours, frais de livraison initiaux compris. Le vendeur peut attendre d'avoir récupéré le produit."],
        ["Exceptions", "Pas de rétractation pour certains biens : produits personnalisés, denrées périssables, contenus numériques déjà téléchargés avec votre accord…"],
      ],
    },
  },
  {
    id: "nl-garantie",
    categorie: "Achats",
    titre: "Faire jouer la garantie légale (conformité)",
    court: "Produit en panne ou défectueux",
    icone: "🛠️",
    champs: [
      ...EXPEDITEUR,
      ...dest("Vendeur", "Le magasin ou site où vous avez acheté (pas le fabricant)"),
      { id: "produit", label: "Produit", requis: true, groupe: "Votre achat", aide: "Marque et modèle" },
      { id: "num_commande", label: "Numéro de commande ou de facture", groupe: "Votre achat" },
      { id: "date_achat", label: "Date d'achat ou de livraison", type: "date", requis: true, groupe: "Votre achat" },
      { id: "defaut", label: "Description du problème", type: "textarea", requis: true, max: 600, groupe: "Votre achat" },
      { id: "solution", label: "Vous demandez", type: "select", groupe: "Votre achat",
        options: opt(["reparation", "La réparation"], ["remplacement", "Le remplacement"]) },
      ...FIN,
    ],
    objet: () => "Beroep op de wettelijke garantie (non-conformiteit)",
    references: (d) => [ref("Bestel- of factuurnummer", d.num_commande)],
    corps: (d, ctx) => {
      const recent = !avant(plusMois(d.date_achat, 12), ctx.date);
      return [
        P(`Op ${de(d.date_achat)} heb ik bij u het volgende product gekocht: ${d.produit}${d.num_commande ? ` (bestel- of factuurnummer ${d.num_commande})` : ""}.`),
        P(`Het product vertoont het volgende gebrek: ${d.defaut}`),
        J("Op grond van artikel 7:17 van het Burgerlijk Wetboek moet een product de eigenschappen bezitten die ik op grond van de overeenkomst mocht verwachten, ook wat de levensduur betreft. Dat is hier niet het geval."
          + (recent ? " Omdat het gebrek zich binnen een jaar na de levering heeft geopenbaard, wordt vermoed dat het al bij de levering aanwezig was." : "")),
        J(`Ik verzoek u daarom om kosteloze ${d.solution === "remplacement" ? "vervanging" : "reparatie"} van het product binnen een redelijke termijn, zoals bepaald in artikel 7:21 van het Burgerlijk Wetboek.`),
        P("In de bijlage vindt u een kopie van mijn aankoopbewijs."),
      ];
    },
    pj: () => ["Kopie van de factuur of het kassabon"],
    infos: (d, ctx) => [ctx.u("Signalez le défaut au vendeur dans les deux mois qui suivent sa découverte.")],
    page: {
      intro: "Produit en panne ou qui ne fonctionne pas comme prévu aux Pays-Bas ? Le vendeur doit le réparer ou le remplacer gratuitement tant que le produit aurait normalement dû fonctionner. Votre lettre en néerlandais.",
      conseils: [
        ["Qui contacter", "Le vendeur, pas le fabricant : c'est lui qui vous doit la garantie légale."],
        ["Durée", "Pas de durée fixe : le produit doit durer aussi longtemps qu'on peut raisonnablement l'attendre. Pendant la première année, le défaut est présumé exister dès la livraison."],
        ["Délai pour réagir", "Signalez le défaut au vendeur dans les deux mois qui suivent sa découverte."],
      ],
    },
  },
];
