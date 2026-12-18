// Modèles de lettres : champs du formulaire, texte de la lettre, alertes et contenu de la page.
// Fichier partagé par le serveur (aperçu, PDF) et par le script qui construit les pages du site.
//
// Les textes juridiques citent uniquement des articles vérifiés. Quand une règle est décrite sans
// numéro d'article, c'est volontaire. À faire relire par un professionnel du droit.

export const PRIX_LETTRE = 1.49;
export const MAJ_JURIDIQUE = "décembre 2026";

// ------------------------------------------------------------------ dates

const MOIS = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août",
  "septembre", "octobre", "novembre", "décembre"];

export function lireDate(iso) {
  const m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(iso || "");
  if (!m) return null;
  const d = new Date(Date.UTC(+m[1], +m[2] - 1, +m[3]));
  return d.getUTCDate() === +m[3] ? d : null;
}
export const versIso = (d) => d.toISOString().slice(0, 10);
export function dateFr(iso) {
  const d = typeof iso === "string" ? lireDate(iso) : iso;
  if (!d) return "[date]";
  return `${d.getUTCDate() === 1 ? "1er" : d.getUTCDate()} ${MOIS[d.getUTCMonth()]} ${d.getUTCFullYear()}`;
}
export function plusMois(iso, n) {
  const d = lireDate(iso);
  if (!d) return null;
  const j = d.getUTCDate();
  const r = new Date(Date.UTC(d.getUTCFullYear(), d.getUTCMonth() + n, 1));
  const dernier = new Date(Date.UTC(r.getUTCFullYear(), r.getUTCMonth() + 1, 0)).getUTCDate();
  r.setUTCDate(Math.min(j, dernier));
  return versIso(r);
}
export function plusJours(iso, n) {
  const d = lireDate(iso);
  if (!d) return null;
  d.setUTCDate(d.getUTCDate() + n);
  return versIso(d);
}
const avant = (a, b) => a && b && a < b; // dates ISO comparables en texte

// ------------------------------------------------------------------ champs communs

const opt = (...l) => l.map((x) => (Array.isArray(x) ? { v: x[0], l: x[1] } : { v: x, l: x }));

const EXPEDITEUR = [
  { id: "civilite", label: "Civilité", type: "select", options: opt(["", "—"], "Madame", "Monsieur"), groupe: "Vous" },
  { id: "prenom", label: "Prénom", requis: true, groupe: "Vous" },
  { id: "nom", label: "Nom", requis: true, groupe: "Vous" },
  { id: "adresse", label: "Adresse", requis: true, groupe: "Vous", aide: "Numéro et rue" },
  { id: "cp", label: "Code postal", requis: true, max: 10, groupe: "Vous" },
  { id: "ville", label: "Ville", requis: true, groupe: "Vous" },
];

// annuaire : "auto" = on cherche l'adresse à partir du nom ; "manuel" = particulier (propriétaire…),
// la recherche reste proposée mais les champs d'adresse sont affichés d'emblée.
const destinataire = (label, exemple, annuaire = "auto") => [
  { id: "organisme", label, requis: true, groupe: "Destinataire", aide: exemple, annuaire },
  { id: "org_service", label: "Service (facultatif)", groupe: "Destinataire", aide: "Ex. : Service résiliation", detail: true },
  { id: "org_adresse", label: "Adresse du destinataire", groupe: "Destinataire",
    aide: "Rue, ou boîte postale (TSA, BP, CS…)", detail: true },
  { id: "org_cp", label: "Code postal du destinataire", requis: true, max: 10, groupe: "Destinataire", detail: true },
  { id: "org_ville", label: "Ville du destinataire", requis: true, groupe: "Destinataire", detail: true },
];

const FIN = [
  { id: "lieu", label: "Fait à (ville)", groupe: "Signature", aide: "Par défaut : votre ville" },
  { id: "date", label: "Date de la lettre", type: "date", groupe: "Signature", aide: "Par défaut : aujourd'hui" },
];

const MOTIF_LEGITIME_SPORT = opt(
  ["echeance", "À l'échéance de mon abonnement"],
  ["demenagement", "Déménagement"],
  ["sante", "Raison de santé (certificat médical)"],
  ["emploi", "Perte d'emploi"],
  ["mutation", "Mutation professionnelle"],
);

// ------------------------------------------------------------------ outils de rédaction

const P = (t) => ({ t });
const J = (t) => ({ t, juridique: true }); // paragraphe juridique (flouté dans l'aperçu gratuit)
const ref = (libelle, v) => (v ? `${libelle} : ${v}` : null);

// ------------------------------------------------------------------ les modèles

export const MODELES = [
  // ================================================================ ABONNEMENTS
  {
    id: "box-internet",
    categorie: "Abonnements",
    titre: "Résilier sa box internet",
    court: "Box internet / téléphone fixe",
    icone: "📡",
    champs: [
      ...EXPEDITEUR,
      ...destinataire("Opérateur", "Ex. : nom de votre fournisseur d'accès"),
      { id: "num_client", label: "Numéro client", requis: true, groupe: "Votre contrat" },
      { id: "num_ligne", label: "Numéro de ligne fixe (facultatif)", groupe: "Votre contrat" },
      { id: "engagement", label: "Période d'engagement", type: "select", groupe: "Votre contrat",
        options: opt(["fini", "Terminée ou sans engagement"], ["encours", "Encore en cours"]) },
      { id: "materiel", label: "J'ai du matériel à rendre (box, décodeur)", type: "checkbox", groupe: "Votre contrat", defaut: true },
      ...FIN,
    ],
    objet: () => "Résiliation de mon abonnement internet",
    references: (d) => [ref("N° client", d.num_client), ref("N° de ligne", d.num_ligne)],
    corps: (d) => [
      P(`Par la présente, je vous informe de ma décision de résilier mon abonnement internet souscrit sous le numéro client ${d.num_client}${d.num_ligne ? ` (ligne n° ${d.num_ligne})` : ""}.`),
      J("Conformément à l'article L224-39 du Code de la consommation, je vous demande de faire prendre effet cette résiliation au plus tard dans un délai de dix jours à compter de la réception du présent courrier."),
      d.engagement === "encours"
        ? J("Ma période d'engagement n'étant pas arrivée à son terme, je prends note que des frais pourront m'être facturés, dans la seule limite prévue par l'article L224-28 du Code de la consommation.")
        : null,
      d.materiel ? P("Je vous remercie de m'indiquer les modalités de restitution du matériel mis à ma disposition.") : null,
      P("Je vous prie de cesser tout prélèvement à compter de la date d'effet de la résiliation et de m'adresser une facture de clôture."),
    ],
    page: {
      intro: "Changer de fournisseur ou arrêter internet ? Générez votre lettre de résiliation de box en 2 minutes, avec la référence à la loi qui oblige l'opérateur à agir sous 10 jours.",
      conseils: [
        ["Délai", "La résiliation doit prendre effet au plus tard 10 jours après la réception de votre lettre."],
        ["Engagement", "Si votre engagement de 24 mois est en cours, après le 12e mois l'opérateur ne peut vous facturer plus du quart des mensualités restantes."],
        ["Vous changez d'opérateur ?", "En gardant votre numéro de fixe (portabilité), c'est en principe le nouvel opérateur qui s'occupe de la résiliation : la lettre est alors inutile."],
        ["Le matériel", "Rendez la box et le décodeur en suivant les instructions de l'opérateur et gardez la preuve de dépôt : un matériel non rendu peut être facturé."],
      ],
    },
  },
  {
    id: "forfait-mobile",
    categorie: "Abonnements",
    titre: "Résilier son forfait mobile",
    court: "Forfait mobile",
    icone: "📱",
    champs: [
      ...EXPEDITEUR,
      ...destinataire("Opérateur", "Ex. : nom de votre opérateur mobile"),
      { id: "num_ligne", label: "Numéro de téléphone concerné", requis: true, groupe: "Votre contrat" },
      { id: "num_client", label: "Numéro client (facultatif)", groupe: "Votre contrat" },
      { id: "engagement", label: "Période d'engagement", type: "select", groupe: "Votre contrat",
        options: opt(["fini", "Terminée ou sans engagement"], ["encours", "Encore en cours"]) },
      ...FIN,
    ],
    objet: (d) => `Résiliation de ma ligne mobile n° ${d.num_ligne}`,
    references: (d) => [ref("Ligne", d.num_ligne), ref("N° client", d.num_client)],
    corps: (d) => [
      P(`Par la présente, je vous informe de ma décision de résilier mon forfait mobile associé à la ligne n° ${d.num_ligne}.`),
      J("Conformément à l'article L224-39 du Code de la consommation, je vous demande de faire prendre effet cette résiliation au plus tard dans un délai de dix jours à compter de la réception du présent courrier."),
      d.engagement === "encours"
        ? J("Ma période d'engagement n'étant pas arrivée à son terme, je prends note que des frais pourront m'être facturés, dans la seule limite prévue par l'article L224-28 du Code de la consommation.")
        : null,
      P("Je vous prie de cesser tout prélèvement à compter de la date d'effet de la résiliation et de m'adresser une facture de clôture."),
    ],
    page: {
      intro: "Arrêter un forfait mobile sans changer d'opérateur, ou résilier une ligne en trop : votre lettre prête à envoyer, avec les bonnes références légales.",
      conseils: [
        ["Vous gardez votre numéro ?", "Demandez votre code RIO en appelant le 3179 depuis votre ligne et donnez-le au nouvel opérateur : il résilie l'ancien forfait pour vous, sans lettre."],
        ["Délai", "La résiliation doit prendre effet au plus tard 10 jours après la réception de votre demande."],
        ["Engagement", "Après le 12e mois d'un engagement de 24 mois, les frais sont limités au quart des mensualités restantes."],
      ],
    },
  },
  {
    id: "abonnement",
    categorie: "Abonnements",
    titre: "Résilier un abonnement reconduit automatiquement",
    court: "Magazine, streaming, logiciel…",
    icone: "🔁",
    champs: [
      ...EXPEDITEUR,
      ...destinataire("Société", "Nom de l'entreprise"),
      { id: "service", label: "Nom de l'abonnement", requis: true, groupe: "Votre contrat", aide: "Ex. : abonnement magazine, service en ligne…" },
      { id: "num_client", label: "Numéro d'abonné / client", groupe: "Votre contrat" },
      { id: "informe", label: "Avant la reconduction, avez-vous été prévenu(e) ?", type: "select", groupe: "Votre contrat",
        options: opt(["oui", "Oui, j'ai reçu un avis avant la reconduction"], ["non", "Non, je n'ai reçu aucun avis"]) },
      { id: "date_echeance", label: "Date d'échéance ou de reconduction", type: "date", groupe: "Votre contrat" },
      ...FIN,
    ],
    objet: (d) => `Résiliation de mon abonnement « ${d.service} »`,
    references: (d) => [ref("N° d'abonné", d.num_client)],
    corps: (d) => d.informe === "non"
      ? [
        P(`Par la présente, je vous informe de ma décision de résilier mon abonnement « ${d.service} »${d.num_client ? ` (n° ${d.num_client})` : ""}.`),
        J(`Je n'ai reçu de votre part aucune information sur la possibilité de ne pas reconduire ce contrat${d.date_echeance ? `, reconduit le ${dateFr(d.date_echeance)}` : ""}. En application de l'article L215-1 du Code de la consommation, je peux donc y mettre fin gratuitement, à tout moment, à compter de la date de reconduction.`),
        J("Je vous demande en conséquence de prendre acte de cette résiliation dès réception de ce courrier et de me rembourser, dans un délai de trente jours, les sommes versées après la date de reconduction, déduction faite de celles correspondant à l'exécution du contrat jusqu'à la date de résiliation."),
      ]
      : [
        P(`Par la présente, je vous informe de ma décision de ne pas reconduire mon abonnement « ${d.service} »${d.num_client ? ` (n° ${d.num_client})` : ""}${d.date_echeance ? `, qui prendra donc fin à son échéance du ${dateFr(d.date_echeance)}` : ", qui prendra donc fin à sa prochaine échéance"}.`),
        P("Je vous remercie de cesser tout prélèvement après cette date et de me confirmer la bonne prise en compte de ma demande."),
      ],
    page: {
      intro: "Abonnement reconduit sans prévenir ? La loi Chatel vous permet souvent de l'arrêter à tout moment. Générez votre lettre adaptée à votre situation.",
      conseils: [
        ["La règle (loi Chatel)", "Le professionnel doit vous prévenir par écrit 1 à 3 mois avant la fin de la période. S'il ne l'a pas fait, vous pouvez résilier gratuitement à tout moment après la reconduction."],
        ["Remboursement", "Les sommes payées après la date de reconduction vous sont remboursées sous 30 jours, moins la part déjà consommée."],
        ["Abonnement souscrit en ligne ?", "Le site doit proposer une fonction « résilier » facilement accessible (résiliation « en trois clics »). Elle est valable aussi."],
      ],
    },
  },
  {
    id: "salle-de-sport",
    categorie: "Abonnements",
    titre: "Résilier son abonnement à une salle de sport",
    court: "Salle de sport",
    icone: "🏋️",
    champs: [
      ...EXPEDITEUR,
      ...destinataire("Salle de sport / club", "Nom du club"),
      { id: "num_client", label: "Numéro d'adhérent", groupe: "Votre contrat" },
      { id: "motif", label: "Motif", type: "select", groupe: "Votre contrat", options: MOTIF_LEGITIME_SPORT },
      { id: "date_echeance", label: "Date d'échéance du contrat", type: "date", groupe: "Votre contrat",
        si: { champ: "motif", valeurs: ["echeance"] } },
      ...FIN,
    ],
    objet: () => "Résiliation de mon abonnement",
    references: (d) => [ref("N° d'adhérent", d.num_client)],
    corps: (d) => {
      const motifs = { demenagement: "de mon déménagement", sante: "de mon état de santé, qui ne me permet plus de pratiquer une activité sportive",
        emploi: "de la perte de mon emploi", mutation: "de ma mutation professionnelle" };
      if (d.motif === "echeance" || !motifs[d.motif]) {
        return [
          P(`Par la présente, je vous informe de ma décision de résilier mon abonnement${d.num_client ? ` (adhérent n° ${d.num_client})` : ""} à son échéance${d.date_echeance ? ` du ${dateFr(d.date_echeance)}` : ""}, dans le respect du préavis prévu par mon contrat.`),
          P("Je vous remercie de cesser tout prélèvement après cette date et de me confirmer la prise en compte de ma demande."),
        ];
      }
      return [
        P(`Par la présente, je vous informe de ma décision de résilier mon abonnement${d.num_client ? ` (adhérent n° ${d.num_client})` : ""} en raison ${motifs[d.motif]}, ce qui m'empêche de continuer à fréquenter votre établissement. Vous trouverez ci-joint le justificatif correspondant.`),
        J("La Commission des clauses abusives considère comme abusive la clause qui interdit à l'adhérent de résilier son contrat en cas de motif légitime et impérieux (recommandation n° 87-03 relative aux clubs de sport)."),
        P("Je vous remercie de prendre acte de cette résiliation dans les meilleurs délais, de cesser tout prélèvement et de me le confirmer par écrit."),
      ];
    },
    pj: (d) => (d.motif && d.motif !== "echeance" ? ["Justificatif du motif de résiliation"] : []),
    page: {
      intro: "Déménagement, santé, perte d'emploi ou simple fin d'abonnement : générez la bonne lettre pour quitter votre salle de sport.",
      conseils: [
        ["À l'échéance", "Respectez le préavis indiqué dans votre contrat (souvent 1 à 3 mois avant la date d'échéance)."],
        ["Avant l'échéance", "Un motif légitime (déménagement, santé, perte d'emploi, mutation) permet en général de résilier : joignez toujours un justificatif."],
        ["Lisez votre contrat", "Les conditions de résiliation figurent dans vos conditions générales. Gardez une copie de votre lettre et la preuve d'envoi."],
      ],
    },
  },
  {
    id: "electricite-gaz",
    categorie: "Abonnements",
    titre: "Résilier son contrat d'électricité ou de gaz",
    court: "Électricité / gaz",
    icone: "💡",
    champs: [
      ...EXPEDITEUR,
      ...destinataire("Fournisseur d'énergie", "Nom de votre fournisseur"),
      { id: "num_client", label: "Numéro client", requis: true, groupe: "Votre contrat" },
      { id: "energie", label: "Contrat concerné", type: "select", groupe: "Votre contrat",
        options: opt(["électricité", "Électricité"], ["gaz", "Gaz"], ["électricité et de gaz", "Électricité et gaz"]) },
      { id: "adresse_logement", label: "Adresse du logement concerné", groupe: "Votre contrat", aide: "Si différente de votre adresse actuelle" },
      { id: "pdl", label: "N° PDL/PRM (électricité) ou PCE (gaz)", groupe: "Votre contrat", aide: "Sur votre facture" },
      { id: "date_effet", label: "Date de résiliation souhaitée", type: "date", requis: true, groupe: "Votre contrat",
        aide: "Par exemple votre date de déménagement" },
      { id: "index", label: "Relevé de compteur (facultatif)", groupe: "Votre contrat", aide: "Index relevé le jour du départ" },
      ...FIN,
    ],
    objet: (d) => `Résiliation de mon contrat de fourniture d'${d.energie || "électricité"}`,
    references: (d) => [ref("N° client", d.num_client), ref("PDL / PCE", d.pdl)],
    corps: (d) => [
      P(`Par la présente, je vous informe de ma décision de résilier mon contrat de fourniture d'${d.energie || "électricité"}${d.adresse_logement ? ` pour le logement situé ${d.adresse_logement}` : ""}, avec effet au ${dateFr(d.date_effet)}.`),
      J("Je vous rappelle qu'un consommateur peut résilier son contrat de fourniture d'énergie à tout moment et sans frais."),
      d.index ? P(`Le relevé de mon compteur à cette date est le suivant : ${d.index}.`) : null,
      P("Je vous remercie de m'adresser la facture de clôture établie sur cette base et de cesser tout prélèvement au-delà."),
    ],
    page: {
      intro: "Vous déménagez ou vous quittez un logement ? Générez votre lettre de résiliation d'électricité ou de gaz avec la date de votre choix.",
      conseils: [
        ["Vous changez de fournisseur ?", "Inutile d'écrire : le nouveau fournisseur s'occupe de résilier l'ancien contrat automatiquement."],
        ["Sans frais", "La résiliation d'un contrat d'énergie par un particulier est gratuite, à tout moment."],
        ["Relevez vos compteurs", "Le jour du départ, photographiez vos compteurs : cela évite de payer la consommation du prochain occupant."],
      ],
    },
  },
  {
    id: "compte-bancaire",
    categorie: "Abonnements",
    titre: "Clôturer son compte bancaire",
    court: "Compte bancaire",
    icone: "🏦",
    champs: [
      ...EXPEDITEUR,
      ...destinataire("Banque / agence", "Nom de la banque et de l'agence"),
      { id: "num_compte", label: "Numéro de compte", requis: true, groupe: "Votre compte" },
      { id: "iban_solde", label: "IBAN du compte où virer le solde", groupe: "Votre compte" },
      { id: "moyens", label: "Je joins ma carte bancaire et mes chéquiers non utilisés", type: "checkbox", defaut: true, groupe: "Votre compte" },
      ...FIN,
    ],
    objet: () => "Clôture de mon compte bancaire",
    references: (d) => [ref("Compte n°", d.num_compte)],
    corps: (d) => [
      P(`Par la présente, je vous demande de clôturer le compte n° ${d.num_compte} ouvert à mon nom dans votre établissement, ainsi que l'ensemble des services qui y sont associés.`),
      J("Conformément à l'article L312-1-1 du Code monétaire et financier, le titulaire d'un compte de dépôt peut résilier sa convention de compte à tout moment."),
      d.iban_solde
        ? P(`Je vous remercie de virer le solde créditeur éventuel sur le compte suivant : ${d.iban_solde}.`)
        : P("Je vous remercie de m'indiquer le solde du compte à la date de clôture et de me le restituer."),
      d.moyens ? P("Vous trouverez ci-joint ma carte bancaire et les formules de chèques non utilisées.") : null,
      P("Je vous saurais gré de me confirmer la clôture par écrit."),
    ],
    pj: (d) => (d.moyens ? ["Carte bancaire (coupée)", "Chéquiers non utilisés"] : []),
    page: {
      intro: "Vous changez de banque ou vous fermez un compte en trop ? Générez la lettre de clôture de compte à envoyer à votre agence.",
      conseils: [
        ["Vous changez de banque ?", "Le service de mobilité bancaire est gratuit : la nouvelle banque peut transférer vos prélèvements et virements et clôturer l'ancien compte pour vous."],
        ["Avant d'envoyer", "Vérifiez qu'aucun chèque ou prélèvement n'est encore attendu, et prévenez vos créanciers de votre nouvel IBAN."],
      ],
    },
  },

  // ================================================================ ASSURANCES
  {
    id: "assurance-hamon",
    categorie: "Assurances",
    titre: "Résilier son assurance auto ou habitation après un an (loi Hamon)",
    court: "Assurance auto / habitation après 1 an",
    icone: "🚗",
    champs: [
      ...EXPEDITEUR,
      ...destinataire("Assureur", "Nom de votre assureur"),
      { id: "num_contrat", label: "Numéro de contrat", requis: true, groupe: "Votre contrat" },
      { id: "type", label: "Type de contrat", type: "select", groupe: "Votre contrat",
        options: opt(["automobile", "Auto"], ["moto", "Moto / deux-roues"], ["habitation", "Habitation"]) },
      { id: "date_souscription", label: "Date de souscription", type: "date", requis: true, groupe: "Votre contrat" },
      ...FIN,
    ],
    objet: (d) => `Résiliation de mon contrat d'assurance ${d.type || "automobile"} n° ${d.num_contrat}`,
    references: (d) => [ref("Contrat n°", d.num_contrat)],
    corps: (d) => [
      P(`Par la présente, je vous informe de ma décision de résilier mon contrat d'assurance ${d.type || "automobile"} n° ${d.num_contrat}, souscrit le ${dateFr(d.date_souscription)}.`),
      J("Ce contrat ayant été souscrit il y a plus d'un an, je vous notifie cette résiliation en application de l'article L113-15-2 du Code des assurances. Elle prendra effet un mois après la réception de la présente notification."),
      J("Je vous remercie de me rembourser, dans un délai de trente jours à compter de la date de résiliation, la part de cotisation correspondant à la période pendant laquelle le risque n'est plus couvert."),
    ],
    alertes: (d, ctx) => avant(ctx.date, plusMois(d.date_souscription, 12))
      ? ["Votre contrat a moins d'un an à la date de la lettre : la résiliation « loi Hamon » n'est possible qu'après la première année. Utilisez plutôt la lettre « à l'échéance » ou « changement de situation »."]
      : [],
    page: {
      intro: "Après un an de contrat, vous pouvez quitter votre assurance auto, moto ou habitation à tout moment, sans frais ni justification. Votre lettre en 2 minutes.",
      conseils: [
        ["La règle (loi Hamon)", "Après la première année, résiliation à tout moment, sans frais. Elle prend effet un mois après la réception par l'assureur."],
        ["Assurance obligatoire", "Pour l'assurance auto, ou l'habitation si vous êtes locataire, c'est en principe le nouvel assureur qui fait la démarche pour vous, afin d'éviter toute période sans assurance."],
        ["Remboursement", "L'assureur doit vous rembourser la part de cotisation non utilisée dans les 30 jours."],
      ],
    },
  },
  {
    id: "assurance-echeance",
    categorie: "Assurances",
    titre: "Résilier son assurance à l'échéance (loi Chatel)",
    court: "Assurance à l'échéance",
    icone: "📅",
    champs: [
      ...EXPEDITEUR,
      ...destinataire("Assureur", "Nom de votre assureur"),
      { id: "num_contrat", label: "Numéro de contrat", requis: true, groupe: "Votre contrat" },
      { id: "type", label: "Type de contrat (facultatif)", groupe: "Votre contrat", aide: "Ex. : assurance auto, scolaire, animaux…" },
      { id: "date_echeance", label: "Date d'échéance du contrat", type: "date", requis: true, groupe: "Votre contrat" },
      { id: "avis", label: "Avis d'échéance", type: "select", groupe: "Votre contrat",
        options: opt(["normal", "Reçu à temps (ou je respecte le préavis)"],
          ["tardif", "Reçu moins de 15 jours avant la date limite, ou après"],
          ["absent", "Jamais reçu, et le contrat a été reconduit"]) },
      { id: "date_avis", label: "Date d'envoi de l'avis d'échéance", type: "date", groupe: "Votre contrat",
        si: { champ: "avis", valeurs: ["tardif"] } },
      ...FIN,
    ],
    objet: (d) => `Résiliation de mon contrat d'assurance n° ${d.num_contrat}`,
    references: (d) => [ref("Contrat n°", d.num_contrat)],
    corps: (d) => {
      const c = `mon contrat d'assurance${d.type ? ` ${d.type}` : ""} n° ${d.num_contrat}`;
      if (d.avis === "tardif") {
        return [
          P(`Par la présente, je vous informe de ma décision de résilier ${c}, arrivant à échéance le ${dateFr(d.date_echeance)}.`),
          J(`Votre avis d'échéance${d.date_avis ? `, envoyé le ${dateFr(d.date_avis)},` : ""} m'est parvenu moins de quinze jours avant la date limite de résiliation. Conformément à l'article L113-15-1 du Code des assurances, je dispose d'un délai de vingt jours suivant la date d'envoi de cet avis pour dénoncer la reconduction du contrat.`),
        ];
      }
      if (d.avis === "absent") {
        return [
          P(`Par la présente, je vous informe de ma décision de résilier ${c}.`),
          J("Je n'ai reçu aucun avis d'échéance m'informant de la date limite pour m'opposer à la reconduction de ce contrat. Conformément à l'article L113-15-1 du Code des assurances, je peux y mettre un terme sans pénalités, à tout moment à compter de la date de reconduction. La résiliation prend effet le lendemain de la date figurant sur le cachet de la poste."),
          J("Je vous remercie de me rembourser la part de cotisation correspondant à la période postérieure à la date d'effet de la résiliation."),
        ];
      }
      return [
        P(`Par la présente, je vous informe de ma décision de résilier ${c} à sa date d'échéance du ${dateFr(d.date_echeance)}, dans le respect du délai de préavis prévu au contrat.`),
        P("Je vous remercie de me confirmer la prise en compte de cette résiliation."),
      ];
    },
    page: {
      intro: "Votre assurance se renouvelle automatiquement ? Résiliez-la à l'échéance, ou plus tard si l'assureur ne vous a pas prévenu à temps.",
      conseils: [
        ["Préavis normal", "Souvent 2 mois avant la date d'échéance : il figure dans vos conditions générales."],
        ["Avis reçu en retard (loi Chatel)", "Si l'avis d'échéance arrive moins de 15 jours avant la date limite, vous avez 20 jours après son envoi pour résilier."],
        ["Pas d'avis du tout", "Vous pouvez résilier à tout moment après la reconduction, sans pénalité."],
      ],
    },
  },
  {
    id: "mutuelle",
    categorie: "Assurances",
    titre: "Résilier sa mutuelle santé après un an",
    court: "Mutuelle santé",
    icone: "🩺",
    champs: [
      ...EXPEDITEUR,
      ...destinataire("Mutuelle / organisme", "Nom de votre complémentaire santé"),
      { id: "num_contrat", label: "Numéro d'adhérent ou de contrat", requis: true, groupe: "Votre contrat" },
      { id: "date_souscription", label: "Date d'adhésion", type: "date", requis: true, groupe: "Votre contrat" },
      ...FIN,
    ],
    objet: () => "Résiliation de mon contrat de complémentaire santé",
    references: (d) => [ref("Adhérent / contrat n°", d.num_contrat)],
    corps: (d) => [
      P(`Par la présente, je vous informe de ma décision de résilier mon contrat de complémentaire santé n° ${d.num_contrat}, auquel j'ai adhéré le ${dateFr(d.date_souscription)}.`),
      J("Ce contrat ayant plus d'un an, je vous notifie cette résiliation en application du droit de résiliation sans frais des contrats de complémentaire santé issu de la loi n° 2019-733 du 14 juillet 2019. Elle prendra effet un mois après la réception de la présente notification."),
      P("Je vous remercie de me rembourser la part de cotisation correspondant à la période postérieure à la date d'effet de la résiliation."),
    ],
    alertes: (d, ctx) => avant(ctx.date, plusMois(d.date_souscription, 12))
      ? ["Votre adhésion a moins d'un an : la résiliation à tout moment n'est possible qu'après la première année."]
      : [],
    page: {
      intro: "Après un an d'adhésion, vous pouvez quitter votre mutuelle santé à tout moment, sans frais. Générez votre lettre de résiliation.",
      conseils: [
        ["La règle", "Après la première année, résiliation à tout moment ; elle prend effet un mois après réception."],
        ["Nouvelle mutuelle", "Votre nouvel organisme peut faire la démarche pour vous."],
        ["Mutuelle d'entreprise", "Si elle est obligatoire dans votre entreprise, cette lettre ne s'applique pas : renseignez-vous auprès de votre employeur."],
      ],
    },
  },
  {
    id: "assurance-situation",
    categorie: "Assurances",
    titre: "Résilier son assurance après un changement de situation",
    court: "Assurance : déménagement, mariage, retraite…",
    icone: "🔄",
    champs: [
      ...EXPEDITEUR,
      ...destinataire("Assureur", "Nom de votre assureur"),
      { id: "num_contrat", label: "Numéro de contrat", requis: true, groupe: "Votre contrat" },
      { id: "evenement", label: "Changement de situation", type: "select", groupe: "Votre contrat",
        options: opt(["mon changement de domicile", "Déménagement"],
          ["mon changement de situation matrimoniale", "Mariage, PACS, divorce, séparation"],
          ["mon changement de régime matrimonial", "Changement de régime matrimonial"],
          ["mon changement de profession", "Changement de profession"],
          ["ma retraite ou ma cessation définitive d'activité professionnelle", "Retraite ou cessation d'activité"]) },
      { id: "date_evenement", label: "Date de l'événement", type: "date", requis: true, groupe: "Votre contrat" },
      ...FIN,
    ],
    objet: (d) => `Résiliation de mon contrat d'assurance n° ${d.num_contrat}`,
    references: (d) => [ref("Contrat n°", d.num_contrat)],
    corps: (d) => [
      P(`Par la présente, je vous informe de ma décision de résilier mon contrat d'assurance n° ${d.num_contrat}, en raison de ${d.evenement || "mon changement de domicile"} survenu le ${dateFr(d.date_evenement)}. Vous trouverez ci-joint le justificatif correspondant.`),
      J("Cette résiliation intervient en application de l'article L113-16 du Code des assurances, les risques garantis étant en relation directe avec ma situation antérieure et ne se retrouvant pas dans ma situation nouvelle. Elle prendra effet un mois après la réception de la présente notification."),
      J("Je vous remercie de me rembourser la part de cotisation correspondant à la période pendant laquelle le risque n'est plus couvert."),
    ],
    pj: () => ["Justificatif du changement de situation"],
    alertes: (d, ctx) => avant(plusMois(d.date_evenement, 3), ctx.date)
      ? ["Plus de 3 mois se sont écoulés depuis l'événement : ce motif de résiliation n'est en principe plus utilisable."]
      : [],
    page: {
      intro: "Déménagement, mariage, divorce, changement de métier ou retraite : ces événements peuvent vous permettre de résilier une assurance en cours d'année.",
      conseils: [
        ["Délai", "Envoyez la lettre dans les 3 mois qui suivent l'événement. La résiliation prend effet un mois après réception."],
        ["Condition", "Le contrat doit couvrir des risques liés à votre ancienne situation, qui n'existent plus dans la nouvelle."],
        ["Justificatif", "Joignez une preuve : nouveau bail, acte de mariage, attestation de l'employeur…"],
      ],
    },
  },
  {
    id: "assurance-vente-vehicule",
    categorie: "Assurances",
    titre: "Résilier son assurance auto après la vente du véhicule",
    court: "Assurance auto après vente",
    icone: "🔑",
    champs: [
      ...EXPEDITEUR,
      ...destinataire("Assureur", "Nom de votre assureur"),
      { id: "num_contrat", label: "Numéro de contrat", requis: true, groupe: "Le véhicule" },
      { id: "vehicule", label: "Véhicule (marque et modèle)", requis: true, groupe: "Le véhicule" },
      { id: "immatriculation", label: "Immatriculation", requis: true, max: 20, groupe: "Le véhicule" },
      { id: "date_vente", label: "Date de la vente", type: "date", requis: true, groupe: "Le véhicule" },
      ...FIN,
    ],
    objet: (d) => `Résiliation de mon contrat d'assurance n° ${d.num_contrat} suite à la vente du véhicule`,
    references: (d) => [ref("Contrat n°", d.num_contrat), ref("Véhicule", `${d.vehicule} — ${d.immatriculation}`)],
    corps: (d) => [
      P(`Je vous informe que j'ai vendu le ${dateFr(d.date_vente)} le véhicule ${d.vehicule}, immatriculé ${d.immatriculation}, assuré par le contrat n° ${d.num_contrat}. Vous trouverez ci-joint une copie du certificat de cession.`),
      J("Conformément à l'article L121-11 du Code des assurances, le contrat est suspendu de plein droit à compter du lendemain, à zéro heure, du jour de la vente. Je vous en demande par la présente la résiliation, qui prendra effet à l'expiration d'un délai de dix jours à compter de cette notification."),
      J("Je vous remercie de me rembourser la part de cotisation correspondant à la période pendant laquelle le risque n'est plus couvert."),
    ],
    pj: () => ["Copie du certificat de cession du véhicule"],
    page: {
      intro: "Vous avez vendu votre voiture ? Arrêtez de payer son assurance : générez la lettre de résiliation à joindre au certificat de cession.",
      conseils: [
        ["Automatique ?", "Le contrat est suspendu dès le lendemain de la vente, mais il faut prévenir l'assureur pour le résilier et être remboursé."],
        ["À joindre", "Une copie du certificat de cession (formulaire officiel signé avec l'acheteur)."],
        ["Nouveau véhicule ?", "Vous pouvez aussi demander à transférer le contrat sur votre nouveau véhicule au lieu de le résilier."],
      ],
    },
  },

  // ================================================================ LOGEMENT
  {
    id: "conge-locataire",
    categorie: "Logement",
    titre: "Donner son préavis de départ (congé du locataire)",
    court: "Préavis de départ du logement",
    icone: "🏠",
    destinataireLabel: "Propriétaire",
    champs: [
      ...EXPEDITEUR.map((c) => (c.id === "adresse" ? { ...c, aide: "Adresse du logement que vous quittez" } : c)),
      ...destinataire("Propriétaire ou agence", "Nom du bailleur ou de l'agence qui gère le logement", "manuel"),
      { id: "type_bail", label: "Type de location", type: "select", groupe: "Votre location",
        options: opt(["vide", "Logement vide (non meublé)"], ["meuble", "Logement meublé"]) },
      { id: "date_bail", label: "Date de début du bail (facultatif)", type: "date", groupe: "Votre location" },
      { id: "motif", label: "Préavis réduit à 1 mois ?", type: "select", groupe: "Votre location",
        si: { champ: "type_bail", valeurs: ["vide"] },
        options: opt(["", "Non, préavis normal de 3 mois"],
          ["zone", "Logement situé en zone tendue"],
          ["premier_emploi", "Obtention d'un premier emploi"],
          ["mutation", "Mutation professionnelle"],
          ["perte_emploi", "Perte d'emploi"],
          ["nouvel_emploi", "Nouvel emploi après une perte d'emploi"],
          ["sante", "État de santé justifiant un changement de domicile"],
          ["rsa_aah", "Bénéficiaire du RSA ou de l'AAH"],
          ["social", "Attribution d'un logement social"]) },
      ...FIN,
    ],
    objet: () => "Congé du logement — préavis de départ",
    references: (d) => [ref("Logement", `${d.adresse}, ${d.cp} ${d.ville}`)],
    corps: (d) => {
      const motifs = {
        zone: "le logement est situé dans une zone d'urbanisation où s'applique le préavis réduit (zone tendue)",
        premier_emploi: "je viens d'obtenir mon premier emploi", mutation: "je fais l'objet d'une mutation professionnelle",
        perte_emploi: "j'ai perdu mon emploi", nouvel_emploi: "j'ai obtenu un nouvel emploi consécutif à une perte d'emploi",
        sante: "mon état de santé, constaté par un certificat médical, justifie un changement de domicile",
        rsa_aah: "je suis bénéficiaire du RSA ou de l'allocation aux adultes handicapés",
        social: "je me suis vu attribuer un logement social",
      };
      const debut = `Par la présente, je vous informe de ma décision de quitter le logement que je loue au ${d.adresse}, ${d.cp} ${d.ville}${d.date_bail ? `, en vertu du bail signé le ${dateFr(d.date_bail)}` : ""}.`;
      let preavis;
      if (d.type_bail === "meuble") {
        preavis = J("S'agissant d'une location meublée, et conformément à l'article 25-8 de la loi n° 89-462 du 6 juillet 1989, mon préavis est d'un mois à compter de la réception de cette lettre.");
      } else if (motifs[d.motif]) {
        preavis = J(`Conformément à l'article 15 de la loi n° 89-462 du 6 juillet 1989, mon préavis est réduit à un mois à compter de la réception de cette lettre, car ${motifs[d.motif]}.${d.motif === "zone" ? "" : " Vous trouverez ci-joint le justificatif correspondant."}`);
      } else {
        preavis = J("Conformément à l'article 15 de la loi n° 89-462 du 6 juillet 1989, mon préavis est de trois mois à compter de la réception de cette lettre.");
      }
      return [
        P(debut), preavis,
        P("Je vous propose de convenir ensemble d'une date pour l'état des lieux de sortie et la remise des clés."),
        P("Je vous remercie de me restituer le dépôt de garantie dans les délais légaux. Je vous communiquerai ma nouvelle adresse à cette fin."),
      ];
    },
    pj: (d) => (d.type_bail === "vide" && d.motif && d.motif !== "zone" ? ["Justificatif du motif de préavis réduit"] : []),
    infos: (d, ctx) => {
      const mois = d.type_bail === "meuble" || d.motif ? 1 : 3;
      const fin = plusMois(plusJours(ctx.date, 3), mois);
      return [`Préavis de ${mois} mois. Si votre propriétaire reçoit la lettre vers le ${dateFr(plusJours(ctx.date, 3))}, votre bail prendra fin vers le ${dateFr(fin)}.`];
    },
    page: {
      intro: "Vous quittez votre logement ? Générez votre lettre de préavis avec le bon délai : 3 mois en location vide, 1 mois en meublé, en zone tendue ou dans certains cas (mutation, perte d'emploi, santé…).",
      conseils: [
        ["Comment l'envoyer", "Par lettre recommandée avec accusé de réception, par commissaire de justice, ou remise en main propre contre signature. Le préavis commence à la réception."],
        ["Préavis réduit", "Indiquez le motif et joignez un justificatif (sauf zone tendue) : sinon le préavis de 3 mois s'applique."],
        ["Colocation ou couple", "Si plusieurs personnes sont titulaires du bail, chacune doit signer (ou envoyer sa propre lettre)."],
        ["Pendant le préavis", "Le loyer reste dû jusqu'à la fin du préavis, sauf si un nouveau locataire entre plus tôt avec l'accord du propriétaire."],
      ],
    },
  },
  {
    id: "depot-garantie",
    categorie: "Logement",
    titre: "Réclamer son dépôt de garantie",
    court: "Récupérer son dépôt de garantie",
    icone: "💶",
    destinataireLabel: "Propriétaire",
    champs: [
      ...EXPEDITEUR.map((c) => (c.id === "adresse" ? { ...c, aide: "Votre NOUVELLE adresse" } : c)),
      ...destinataire("Propriétaire ou agence", "Nom du bailleur ou de l'agence", "manuel"),
      { id: "adresse_logement", label: "Adresse du logement quitté", requis: true, groupe: "Le logement" },
      { id: "date_cles", label: "Date de remise des clés", type: "date", requis: true, groupe: "Le logement" },
      { id: "montant", label: "Montant du dépôt de garantie (€)", requis: true, max: 12, groupe: "Le logement" },
      { id: "conforme", label: "État des lieux de sortie", type: "select", groupe: "Le logement",
        options: opt(["oui", "Identique à l'état des lieux d'entrée"], ["non", "Avec des différences"]) },
      ...FIN,
    ],
    objet: () => "Restitution de mon dépôt de garantie",
    references: (d) => [ref("Logement", d.adresse_logement)],
    corps: (d, ctx) => {
      const delai = d.conforme === "non" ? 2 : 1;
      const limite = plusMois(d.date_cles, delai);
      const depasse = avant(limite, ctx.date);
      return [
        P(`J'ai quitté le logement situé ${d.adresse_logement} et vous en ai remis les clés le ${dateFr(d.date_cles)}. L'état des lieux de sortie ${d.conforme === "non" ? "a été établi" : "est conforme à l'état des lieux d'entrée"}.`),
        J("Conformément à l'article 22 de la loi n° 89-462 du 6 juillet 1989, le dépôt de garantie doit être restitué dans un délai maximal d'un mois à compter de la remise des clés lorsque l'état des lieux de sortie est conforme à l'état des lieux d'entrée, et de deux mois dans le cas contraire, déduction faite des sommes restant dues et dûment justifiées."),
        depasse
          ? J(`Ce délai a expiré le ${dateFr(limite)}. Je vous mets donc en demeure de me restituer la somme de ${d.montant} € sous huit jours à compter de la réception de cette lettre. Je vous rappelle qu'à défaut de restitution dans le délai légal, le montant dû est majoré d'une somme égale à 10 % du loyer mensuel hors charges pour chaque période mensuelle commencée en retard.`)
          : P(`Je vous remercie de me restituer la somme de ${d.montant} € au plus tard le ${dateFr(limite)}, par virement ou par chèque envoyé à l'adresse ci-dessus, accompagnée le cas échéant des justificatifs des sommes retenues.`),
      ];
    },
    infos: (d) => {
      const limite = plusMois(d.date_cles, d.conforme === "non" ? 2 : 1);
      return limite ? [`Date limite de restitution : ${dateFr(limite)}.`] : [];
    },
    page: {
      intro: "Votre ancien propriétaire tarde à rendre votre dépôt de garantie ? La lettre calcule la date limite et, si elle est dépassée, rappelle la pénalité de 10 % par mois de retard.",
      conseils: [
        ["Délais", "1 mois après la remise des clés si l'état des lieux de sortie est conforme, 2 mois sinon."],
        ["Pénalité de retard", "10 % du loyer mensuel hors charges par mois de retard commencé."],
        ["Retenues", "Le propriétaire ne peut retenir que des sommes justifiées (réparations, loyers impayés…)."],
        ["Sans réponse ?", "Vous pouvez saisir la commission départementale de conciliation (gratuit), puis le tribunal."],
      ],
    },
  },

  // ================================================================ ACHATS
  {
    id: "retractation",
    categorie: "Achats",
    titre: "Se rétracter d'un achat en ligne ou à domicile",
    court: "Rétractation (14 jours)",
    icone: "↩️",
    champs: [
      ...EXPEDITEUR,
      ...destinataire("Vendeur / société", "Nom du vendeur"),
      { id: "nature", label: "Il s'agit", type: "select", groupe: "Votre achat",
        options: opt(["bien", "D'un produit"], ["service", "D'un service (abonnement, prestation…)"]) },
      { id: "articles", label: "Produit(s) ou service concerné(s)", requis: true, type: "textarea", max: 400, groupe: "Votre achat" },
      { id: "num_commande", label: "Numéro de commande", groupe: "Votre achat" },
      { id: "date_commande", label: "Date de la commande", type: "date", requis: true, groupe: "Votre achat" },
      { id: "date_reception", label: "Date de réception", type: "date", groupe: "Votre achat",
        si: { champ: "nature", valeurs: ["bien"] } },
      ...FIN,
    ],
    objet: (d) => `Exercice de mon droit de rétractation${d.num_commande ? ` — commande n° ${d.num_commande}` : ""}`,
    references: (d) => [ref("Commande n°", d.num_commande)],
    corps: (d) => [
      P(`Par la présente, je vous notifie ma décision de me rétracter du contrat portant sur ${d.nature === "service" ? "la prestation de services" : "la vente du bien"} ci-dessous :`),
      P(d.articles),
      P(`Commandé le ${dateFr(d.date_commande)}${d.nature !== "service" && d.date_reception ? `, reçu le ${dateFr(d.date_reception)}` : ""}.`),
      J("Conformément aux articles L221-18 et suivants du Code de la consommation, je vous remercie de me rembourser la totalité des sommes versées, y compris les frais de livraison initiaux, au plus tard dans les quatorze jours suivant la réception de la présente."),
      d.nature !== "service" ? P("Je vous remercie de m'indiquer les modalités de retour du bien.") : null,
    ],
    alertes: (d, ctx) => {
      const depart = d.nature === "service" ? d.date_commande : (d.date_reception || d.date_commande);
      const limite = plusJours(depart, 14);
      return limite && avant(limite, ctx.date)
        ? [`Le délai de 14 jours semble dépassé (fin le ${dateFr(limite)}). Il peut être prolongé jusqu'à 12 mois si le vendeur ne vous a pas informé de votre droit de rétractation.`]
        : [];
    },
    infos: (d) => {
      const depart = d.nature === "service" ? d.date_commande : (d.date_reception || d.date_commande);
      const limite = plusJours(depart, 14);
      return limite ? [`Fin du délai de rétractation : ${dateFr(limite)}. Envoyez la lettre avant cette date.`] : [];
    },
    page: {
      intro: "Achat sur internet, par téléphone ou lors d'un démarchage à domicile : vous avez 14 jours pour changer d'avis. Générez votre lettre de rétractation.",
      conseils: [
        ["Délai", "14 jours à partir de la réception du produit, ou de la signature du contrat pour un service."],
        ["Remboursement", "Sous 14 jours, frais de livraison initiaux compris. Le vendeur peut attendre d'avoir récupéré le produit."],
        ["Exceptions", "Pas de rétractation pour certains biens : produits personnalisés, denrées périssables, contenus numériques déjà téléchargés avec votre accord…"],
        ["Achat en magasin", "Il n'y a pas de droit de rétractation légal pour un achat en magasin (sauf geste commercial du vendeur)."],
      ],
    },
  },
  {
    id: "garantie-conformite",
    categorie: "Achats",
    titre: "Faire jouer la garantie légale de conformité",
    court: "Produit en panne ou défectueux",
    icone: "🛠️",
    champs: [
      ...EXPEDITEUR,
      ...destinataire("Vendeur", "Le magasin ou site où vous avez acheté (pas le fabricant)"),
      { id: "produit", label: "Produit", requis: true, groupe: "Votre achat", aide: "Marque et modèle" },
      { id: "num_commande", label: "Numéro de commande ou de facture", groupe: "Votre achat" },
      { id: "date_achat", label: "Date d'achat ou de livraison", type: "date", requis: true, groupe: "Votre achat" },
      { id: "defaut", label: "Description du problème", type: "textarea", requis: true, max: 600, groupe: "Votre achat" },
      { id: "solution", label: "Vous demandez", type: "select", groupe: "Votre achat",
        options: opt(["la réparation", "La réparation"], ["le remplacement", "Le remplacement"]) },
      ...FIN,
    ],
    objet: () => "Mise en œuvre de la garantie légale de conformité",
    references: (d) => [ref("Commande / facture n°", d.num_commande)],
    corps: (d) => [
      P(`Le ${dateFr(d.date_achat)}, j'ai acheté auprès de vous le produit suivant : ${d.produit}${d.num_commande ? ` (commande ou facture n° ${d.num_commande})` : ""}.`),
      P(`Ce produit présente le défaut suivant : ${d.defaut}`),
      J("Conformément aux articles L217-3 et suivants du Code de la consommation, le vendeur répond des défauts de conformité qui apparaissent dans un délai de deux ans à compter de la délivrance du bien."),
      J(`Je vous demande donc ${d.solution || "la réparation"} du produit, sans frais pour moi, dans les meilleurs délais. À défaut, je me réserve le droit de demander une réduction du prix ou la résolution de la vente.`),
      P("Vous trouverez ci-joint une copie de ma facture."),
    ],
    pj: () => ["Copie de la facture ou du bon de commande"],
    alertes: (d, ctx) => avant(plusMois(d.date_achat, 24), ctx.date)
      ? ["L'achat date de plus de 2 ans : la garantie légale de conformité ne s'applique plus en principe (la garantie des vices cachés reste parfois possible)."]
      : [],
    page: {
      intro: "Produit en panne ou qui ne fonctionne pas comme prévu ? Le vendeur doit le réparer ou le remplacer gratuitement pendant 2 ans. Générez votre lettre de réclamation.",
      conseils: [
        ["Qui contacter", "Le vendeur, pas le fabricant : c'est lui qui vous doit la garantie légale."],
        ["Durée", "2 ans à compter de la livraison pour un bien neuf. Pendant ce délai, vous n'avez pas à prouver que le défaut existait à l'achat."],
        ["Gratuit", "Réparation ou remplacement sans frais pour vous (transport compris)."],
      ],
    },
  },
  {
    id: "contestation-prelevement",
    categorie: "Achats",
    titre: "Contester un prélèvement après une résiliation",
    court: "Prélèvement après résiliation",
    icone: "⛔",
    champs: [
      ...EXPEDITEUR,
      ...destinataire("Société", "Celle qui continue à prélever"),
      { id: "num_client", label: "Numéro client", groupe: "Le litige" },
      { id: "date_resiliation", label: "Date d'effet de la résiliation", type: "date", requis: true, groupe: "Le litige" },
      { id: "montant", label: "Montant total prélevé à tort (€)", requis: true, max: 12, groupe: "Le litige" },
      { id: "details", label: "Dates et montants des prélèvements", type: "textarea", max: 400, groupe: "Le litige",
        aide: "Ex. : 5 janvier : 29,99 € ; 5 février : 29,99 €" },
      ...FIN,
    ],
    objet: () => "Remboursement de prélèvements effectués après résiliation",
    references: (d) => [ref("N° client", d.num_client)],
    corps: (d) => [
      P(`Mon contrat${d.num_client ? ` (client n° ${d.num_client})` : ""} a été résilié avec effet au ${dateFr(d.date_resiliation)}. Vous avez pourtant continué à prélever des sommes sur mon compte après cette date${d.details ? ` : ${d.details}` : "."}`),
      P(`Ces prélèvements n'ont plus de fondement. Je vous demande donc de me rembourser la somme de ${d.montant} € dans un délai de huit jours à compter de la réception de cette lettre, et de cesser immédiatement tout nouveau prélèvement.`),
      J("À défaut, je demanderai à ma banque le remboursement de ces prélèvements et me réserve la possibilité d'engager toute action utile pour obtenir le remboursement des sommes indûment perçues."),
    ],
    pj: () => ["Copie de la confirmation de résiliation (si vous l'avez)", "Relevé bancaire faisant apparaître les prélèvements"],
    page: {
      intro: "Une entreprise continue de prélever après votre résiliation ? Réclamez le remboursement par écrit, et pensez à prévenir votre banque.",
      conseils: [
        ["Votre banque", "Pour un prélèvement SEPA autorisé, vous pouvez demander le remboursement sans justification dans les 8 semaines. Pour un prélèvement non autorisé, le délai est de 13 mois."],
        ["Révoquez le mandat", "Demandez à votre banque de révoquer le mandat de prélèvement de cette société."],
        ["Gardez les preuves", "Confirmation de résiliation, accusé de réception, relevés bancaires."],
      ],
    },
  },
];

export const PAR_ID = Object.fromEntries(MODELES.map((m) => [m.id, m]));
export const CATEGORIES = [...new Set(MODELES.map((m) => m.categorie))];

// ------------------------------------------------------------------ validation et rendu

const LONGUEUR_MAX = { text: 120, textarea: 600, date: 10, select: 80 };

/** Nettoie et vérifie les données du formulaire. Renvoie { donnees, erreurs }. */
export function valider(modele, brut = {}) {
  const d = {};
  const erreurs = [];
  for (const c of modele.champs) {
    const type = c.type || "text";
    let v = brut[c.id];
    if (type === "checkbox") { d[c.id] = v === true || v === "true" || v === "on"; continue; }
    v = typeof v === "string" ? v.replace(/[\u0000-\u0008\u000B-\u001F\u007F]/g, "").trim() : "";
    if (type !== "textarea") v = v.replace(/\s+/g, " ");
    const max = c.max || LONGUEUR_MAX[type] || 120;
    if (v.length > max) v = v.slice(0, max);
    if (c.id === "montant") v = v.replace(/€|eur(os?)?/gi, "").trim();
    if (type === "date" && v && !lireDate(v)) { erreurs.push(`${c.label} : date invalide`); v = ""; }
    if (type === "select" && v && !c.options.some((o) => o.v === v)) v = "";
    if (type === "select" && !v && !c.options.some((o) => o.v === "")) v = c.options[0].v;
    const visible = !c.si || c.si.valeurs.includes(d[c.si.champ] ?? brut[c.si.champ]);
    if (!visible) v = "";
    if (c.requis && visible && !v) erreurs.push(`${c.label} : obligatoire`);
    d[c.id] = v;
  }
  return { donnees: d, erreurs };
}

export function aujourdhuiParis() {
  return new Intl.DateTimeFormat("fr-CA", { timeZone: "Europe/Paris" }).format(new Date());
}

/** Construit la lettre sous forme de blocs, utilisés pour l'aperçu et pour le PDF. */
export function rediger(modele, d, aujourdhui = aujourdhuiParis()) {
  const ctx = { date: d.date || aujourdhui };
  const nomComplet = [d.prenom, d.nom].filter(Boolean).join(" ");
  const civ = d.civilite && d.civilite !== "—" ? `${d.civilite} ` : "";
  const nettoyer = (l) => (l || []).filter(Boolean);
  return {
    expediteur: nettoyer([`${civ}${nomComplet}`, d.adresse, `${d.cp} ${d.ville}`.trim()]),
    destinataire: nettoyer([d.organisme, d.org_service, d.org_adresse, `${d.org_cp} ${d.org_ville}`.trim()]),
    lieuDate: `À ${d.lieu || d.ville || "[ville]"}, le ${dateFr(ctx.date)}`,
    envoi: "Lettre recommandée avec avis de réception",
    objet: modele.objet(d, ctx),
    references: nettoyer(modele.references?.(d, ctx)),
    salutation: "Madame, Monsieur,",
    paragraphes: nettoyer(modele.corps(d, ctx)),
    formule: "Je vous prie d'agréer, Madame, Monsieur, l'expression de mes salutations distinguées.",
    signature: nomComplet,
    pj: nettoyer(modele.pj?.(d, ctx)),
    alertes: nettoyer(modele.alertes?.(d, ctx)),
    infos: nettoyer(modele.infos?.(d, ctx)),
  };
}

/** Version « aperçu gratuit » : le texte des paragraphes juridiques est remplacé par des lettres au hasard. */
export function masquer(lettre) {
  const brouiller = (t) => t.replace(/[A-Za-zÀ-ÿ0-9]/g, () => "abcdefghijklmnopqrstuvwxyz"[Math.floor(Math.random() * 26)]);
  return {
    ...lettre,
    // seul le premier paragraphe reste lisible (sauf s'il est juridique)
    paragraphes: lettre.paragraphes.map((p, i) =>
      i > 0 || p.juridique ? { t: brouiller(p.t), juridique: Boolean(p.juridique), masque: true } : p),
  };
}
