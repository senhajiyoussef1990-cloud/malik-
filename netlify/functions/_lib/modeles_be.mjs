// Modèles de lettres pour la BELGIQUE : chaque lettre existe en français et en néerlandais.
// Droit belge. Les règles décrites sans numéro d'article le sont volontairement.
// À faire relire par un professionnel du droit belge.
//
// Les libellés du formulaire et les conseils sont écrits en français et traduits dans
// traductions.mjs ; le texte de la lettre est écrit ici dans ses deux langues (fonction L).
import {
  avant, dateEn, destinataire, EXPEDITEUR, FIN, J, L, moisSuivant, opt, P, plusJours, plusMois, ref,
} from "./base.mjs";

const de = (ctx, iso) => dateEn(ctx.langue, iso); // date dans la langue de la lettre
const num = (ctx, v) => (v ? L(ctx, { fr: ` (n° ${v})`, nl: ` (nr. ${v})` }) : "");

export const MODELES_BE = [
  // ================================================================ ABONNEMENTS
  {
    id: "be-telecom",
    categorie: "Abonnements",
    titre: "Résilier un abonnement internet, télévision ou GSM",
    court: "Internet, télévision, GSM",
    icone: "📡",
    champs: [
      ...EXPEDITEUR,
      ...destinataire("Opérateur", "Ex. : Proximus, Telenet, Orange, VOO, Scarlet…"),
      { id: "service", label: "Abonnement concerné", type: "select", groupe: "Votre contrat",
        options: opt(["internet", "Internet"], ["tv", "Télévision"], ["mobile", "GSM / mobile"], ["pack", "Pack (plusieurs services)"]) },
      { id: "num_client", label: "Numéro client", requis: true, groupe: "Votre contrat" },
      { id: "num_ligne", label: "Numéro de ligne ou de GSM (facultatif)", groupe: "Votre contrat" },
      { id: "date_debut", label: "Date de début du contrat (facultatif)", type: "date", groupe: "Votre contrat" },
      { id: "date_effet", label: "Date de fin souhaitée (facultatif)", type: "date", groupe: "Votre contrat",
        aide: "Laissez vide pour une résiliation dès réception de la lettre" },
      { id: "materiel", label: "J'ai du matériel à rendre (modem, décodeur)", type: "checkbox", groupe: "Votre contrat", defaut: true },
      ...FIN,
    ],
    objet: (d, ctx) => L(ctx, { fr: "Résiliation de mon abonnement", nl: "Opzegging van mijn abonnement" }),
    references: (d, ctx) => [ref(L(ctx, { fr: "N° client", nl: "Klantnummer" }), d.num_client),
      ref(L(ctx, { fr: "Ligne", nl: "Lijn" }), d.num_ligne)],
    corps: (d, ctx) => {
      const service = {
        internet: { fr: "mon abonnement internet", nl: "mijn internetabonnement" },
        tv: { fr: "mon abonnement de télévision", nl: "mijn televisieabonnement" },
        mobile: { fr: "mon abonnement GSM", nl: "mijn gsm-abonnement" },
        pack: { fr: "mon pack d'abonnements", nl: "mijn bundel van abonnementen" },
      }[d.service || "internet"];
      const effet = d.date_effet
        ? L(ctx, { fr: `, avec effet au ${de(ctx, d.date_effet)}`, nl: `, met ingang van ${de(ctx, d.date_effet)}` })
        : L(ctx, { fr: ", avec effet dès la réception de la présente", nl: ", met ingang vanaf de ontvangst van deze brief" });
      const ligne = d.num_ligne ? L(ctx, { fr: `, ligne ${d.num_ligne}`, nl: `, lijn ${d.num_ligne}` }) : "";
      return [
        P(L(ctx, {
          fr: `Par la présente, je vous informe de ma décision de résilier ${service.fr} (numéro client ${d.num_client}${ligne})${effet}.`,
          nl: `Hierbij deel ik u mee dat ik ${service.nl} (klantnummer ${d.num_client}${ligne}) opzeg${effet}.`,
        })),
        J(L(ctx, {
          fr: "Conformément à la loi du 13 juin 2005 relative aux communications électroniques, le consommateur peut résilier son contrat à tout moment, sans devoir motiver sa décision. Au-delà des six premiers mois du contrat, cette résiliation ne peut donner lieu à aucune indemnité.",
          nl: "Overeenkomstig de wet van 13 juni 2005 betreffende de elektronische communicatie kan de consument zijn overeenkomst op elk moment opzeggen, zonder zijn beslissing te moeten motiveren. Na de eerste zes maanden van de overeenkomst mag deze opzegging geen aanleiding geven tot enige vergoeding.",
        })),
        d.materiel ? P(L(ctx, {
          fr: "Je vous remercie de m'indiquer comment vous restituer le matériel mis à ma disposition.",
          nl: "Gelieve mij mee te delen hoe ik de ter beschikking gestelde apparatuur kan terugbezorgen.",
        })) : null,
        P(L(ctx, {
          fr: "Je vous remercie de me confirmer cette résiliation par écrit, de cesser toute facturation à partir de sa date d'effet et de m'adresser un décompte final.",
          nl: "Gelieve mij deze opzegging schriftelijk te bevestigen, de facturatie stop te zetten vanaf de datum waarop ze ingaat en mij een eindafrekening te bezorgen.",
        })),
      ];
    },
    alertes: (d, ctx) => avant(ctx.date, plusMois(d.date_debut, 6))
      ? [ctx.u("Votre contrat a moins de 6 mois : l'opérateur peut vous réclamer les mensualités restantes jusqu'à la fin du 6e mois.")]
      : [],
    page: {
      intro: "Vous quittez votre opérateur internet, télé ou GSM ? En Belgique, vous pouvez résilier à tout moment, sans frais après 6 mois. Générez votre lettre en 2 minutes.",
      conseils: [
        ["Vous changez d'opérateur ?", "Pour internet et la télévision, Easy Switch permet au nouvel opérateur de résilier l'ancien contrat pour vous. Pour un GSM, en gardant votre numéro, le nouvel opérateur s'en charge aussi : la lettre est alors inutile."],
        ["Les 6 premiers mois", "Si vous résiliez avant 6 mois, l'opérateur peut réclamer les mensualités restantes jusqu'à la fin du 6e mois. Après, la résiliation est gratuite."],
        ["Le matériel", "Rendez modem et décodeur selon les instructions de l'opérateur et gardez la preuve de dépôt."],
      ],
    },
  },
  {
    id: "be-energie",
    categorie: "Abonnements",
    titre: "Résilier son contrat d'électricité ou de gaz",
    court: "Électricité / gaz",
    icone: "💡",
    champs: [
      ...EXPEDITEUR,
      ...destinataire("Fournisseur d'énergie", "Ex. : Engie, Luminus, TotalEnergies, Eneco, Mega…"),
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
    objet: (d, ctx) => L(ctx, { fr: "Résiliation de mon contrat de fourniture d'énergie", nl: "Opzegging van mijn energieleveringscontract" }),
    references: (d, ctx) => [ref(L(ctx, { fr: "N° client", nl: "Klantnummer" }), d.num_client), ref("EAN", d.ean)],
    corps: (d, ctx) => {
      const e = { elec: { fr: "d'électricité", nl: "elektriciteit" }, gaz: { fr: "de gaz", nl: "gas" },
        les2: { fr: "d'électricité et de gaz", nl: "elektriciteit en gas" } }[d.energie || "elec"];
      const lieu = d.adresse_logement ? L(ctx, { fr: ` pour le logement situé ${d.adresse_logement}`, nl: ` voor de woning gelegen te ${d.adresse_logement}` }) : "";
      return [
        P(L(ctx, {
          fr: `Par la présente, je vous informe de ma décision de résilier mon contrat de fourniture ${e.fr}${lieu}, avec effet au ${de(ctx, d.date_effet)}.`,
          nl: `Hierbij deel ik u mee dat ik mijn contract voor de levering van ${e.nl}${lieu} opzeg, met ingang van ${de(ctx, d.date_effet)}.`,
        })),
        J(L(ctx, {
          fr: "Je vous rappelle que le client résidentiel peut résilier à tout moment son contrat de fourniture d'électricité ou de gaz, sans indemnité, moyennant un préavis d'un mois.",
          nl: "Ik herinner u eraan dat de huishoudelijke afnemer zijn contract voor de levering van elektriciteit of gas op elk moment kan opzeggen, zonder vergoeding, mits een opzeggingstermijn van één maand.",
        })),
        d.motif === "demenagement" ? P(L(ctx, {
          fr: "Je quitte ce logement : vous trouverez ci-joint le document de reprise des énergies.",
          nl: "Ik verlaat deze woning: in bijlage vindt u het energieovernamedocument.",
        })) : null,
        d.index ? P(L(ctx, { fr: `Relevé des compteurs : ${d.index}.`, nl: `Meterstanden: ${d.index}.` })) : null,
        P(L(ctx, {
          fr: "Je vous remercie de m'adresser la facture de clôture et de mettre fin à la domiciliation à partir de cette date.",
          nl: "Gelieve mij de eindafrekening te bezorgen en de domiciliëring vanaf die datum stop te zetten.",
        })),
      ];
    },
    pj: (d, ctx) => (d.motif === "demenagement" ? [L(ctx, { fr: "Document de reprise des énergies", nl: "Energieovernamedocument" })] : []),
    alertes: (d, ctx) => d.motif !== "demenagement" && avant(d.date_effet, plusMois(ctx.date, 1))
      ? [ctx.u("Le préavis est d'un mois : la date choisie est sans doute trop proche (au plus tôt vers le {date}).", { date: ctx.du(plusMois(plusJours(ctx.date, 3), 1)) })]
      : [],
    page: {
      intro: "Vous déménagez ou vous arrêtez un contrat d'énergie ? En Belgique, la résiliation est gratuite à tout moment, avec un préavis d'un mois. Générez votre lettre.",
      conseils: [
        ["Vous changez de fournisseur ?", "Inutile d'écrire : le nouveau fournisseur s'occupe de résilier l'ancien contrat, sans frais."],
        ["Déménagement", "Complétez le document de reprise des énergies avec le nouvel occupant ou le propriétaire, et relevez les compteurs le jour du départ."],
        ["Sans frais", "Un client résidentiel peut résilier à tout moment, sans indemnité, avec un préavis d'un mois."],
      ],
    },
  },
  {
    id: "be-salle-de-sport",
    categorie: "Abonnements",
    titre: "Résilier son abonnement à une salle de sport",
    court: "Salle de sport",
    icone: "🏋️",
    champs: [
      ...EXPEDITEUR,
      ...destinataire("Salle de sport / club", "Ex. : Basic-Fit, Jims…"),
      { id: "num_client", label: "Numéro de membre", groupe: "Votre contrat" },
      { id: "motif", label: "Motif", type: "select", groupe: "Votre contrat",
        options: opt(["echeance", "À l'échéance de mon abonnement"], ["demenagement", "Déménagement"], ["sante", "Raison de santé (certificat médical)"]) },
      { id: "date_echeance", label: "Date d'échéance du contrat", type: "date", groupe: "Votre contrat",
        si: { champ: "motif", valeurs: ["echeance"] } },
      ...FIN,
    ],
    objet: (d, ctx) => L(ctx, { fr: "Résiliation de mon abonnement", nl: "Opzegging van mijn abonnement" }),
    references: (d, ctx) => [ref(L(ctx, { fr: "N° de membre", nl: "Lidnummer" }), d.num_client)],
    corps: (d, ctx) => {
      if (d.motif === "demenagement" || d.motif === "sante") {
        const raison = d.motif === "sante"
          ? { fr: "de mon état de santé, attesté par le certificat médical ci-joint", nl: "mijn gezondheidstoestand, zoals blijkt uit het bijgevoegde medisch attest" }
          : { fr: "de mon déménagement", nl: "mijn verhuis" };
        return [
          P(L(ctx, {
            fr: `Par la présente, je vous informe de ma décision de résilier mon abonnement${num(ctx, d.num_client)} en raison ${raison.fr}, qui m'empêche de continuer à fréquenter votre établissement.`,
            nl: `Hierbij zeg ik mijn abonnement${num(ctx, d.num_client)} op wegens ${raison.nl}, waardoor ik uw centrum niet langer kan bezoeken.`,
          })),
          J(L(ctx, {
            fr: "Une clause qui m'interdirait de mettre fin au contrat malgré un motif légitime et durable pourrait être considérée comme abusive au sens du Code de droit économique.",
            nl: "Een beding dat mij zou verbieden de overeenkomst te beëindigen ondanks een gegronde en blijvende reden, zou als onrechtmatig kunnen worden beschouwd in de zin van het Wetboek van economisch recht.",
          })),
          P(L(ctx, {
            fr: "Je vous remercie de prendre acte de cette résiliation, de cesser toute domiciliation et de me le confirmer par écrit.",
            nl: "Gelieve deze opzegging te aanvaarden, de domiciliëring stop te zetten en mij dit schriftelijk te bevestigen.",
          })),
        ];
      }
      const ech = d.date_echeance ? L(ctx, { fr: ` du ${de(ctx, d.date_echeance)}`, nl: ` van ${de(ctx, d.date_echeance)}` }) : "";
      return [
        P(L(ctx, {
          fr: `Par la présente, je vous informe de ma décision de résilier mon abonnement${num(ctx, d.num_client)} à son échéance${ech}, dans le respect du préavis prévu par les conditions générales.`,
          nl: `Hierbij zeg ik mijn abonnement${num(ctx, d.num_client)} op tegen de vervaldag${ech}, met inachtneming van de opzeggingstermijn uit de algemene voorwaarden.`,
        })),
        P(L(ctx, {
          fr: "Je vous remercie de cesser toute domiciliation après cette date et de me confirmer la prise en compte de ma demande.",
          nl: "Gelieve de domiciliëring na die datum stop te zetten en mij de ontvangst van deze opzegging te bevestigen.",
        })),
      ];
    },
    pj: (d, ctx) => (d.motif === "sante" ? [L(ctx, { fr: "Certificat médical", nl: "Medisch attest" })]
      : d.motif === "demenagement" ? [L(ctx, { fr: "Preuve du déménagement", nl: "Bewijs van verhuis" })] : []),
    page: {
      intro: "Fin d'abonnement, déménagement ou raison de santé : générez la bonne lettre pour quitter votre salle de sport.",
      conseils: [
        ["Lisez vos conditions", "Le préavis et la façon de résilier figurent dans vos conditions générales. Certaines chaînes permettent aussi de résilier en ligne."],
        ["Motif sérieux", "Un déménagement ou un problème de santé durable justifie en général une résiliation anticipée : joignez une preuve."],
        ["Domiciliation", "Après la date de fin, vous pouvez demander à votre banque de bloquer la domiciliation."],
      ],
    },
  },

  // ================================================================ ASSURANCES
  {
    id: "be-assurance",
    categorie: "Assurances",
    titre: "Résilier son assurance à l'échéance",
    court: "Assurance (auto, habitation, familiale…)",
    icone: "📅",
    champs: [
      ...EXPEDITEUR,
      ...destinataire("Assureur", "Ex. : AG, AXA, Ethias, KBC, Belfius, P&V…"),
      { id: "num_contrat", label: "Numéro de contrat (police)", requis: true, groupe: "Votre contrat" },
      { id: "type", label: "Type d'assurance (facultatif)", groupe: "Votre contrat", aide: "Ex. : auto, incendie, familiale…" },
      { id: "date_echeance", label: "Date d'échéance annuelle", type: "date", requis: true, groupe: "Votre contrat" },
      ...FIN,
    ],
    objet: (d, ctx) => L(ctx, { fr: `Résiliation de mon contrat d'assurance n° ${d.num_contrat}`, nl: `Opzegging van mijn verzekeringsovereenkomst nr. ${d.num_contrat}` }),
    references: (d, ctx) => [ref(L(ctx, { fr: "Police n°", nl: "Polisnummer" }), d.num_contrat)],
    corps: (d, ctx) => {
      const type = d.type ? ` ${d.type}` : "";
      return [
        P(L(ctx, {
          fr: `Par la présente, je résilie mon contrat d'assurance${type} n° ${d.num_contrat} à sa date d'échéance du ${de(ctx, d.date_echeance)}.`,
          nl: `Hierbij zeg ik mijn verzekeringsovereenkomst${type} nr. ${d.num_contrat} op tegen de vervaldag van ${de(ctx, d.date_echeance)}.`,
        })),
        J(L(ctx, {
          fr: "Cette résiliation vous est notifiée par envoi recommandé au moins trois mois avant la date d'échéance, conformément à l'article 85 de la loi du 4 avril 2014 relative aux assurances.",
          nl: "Deze opzegging wordt u ten minste drie maanden vóór de vervaldag bij aangetekende zending betekend, overeenkomstig artikel 85 van de wet van 4 april 2014 betreffende de verzekeringen.",
        })),
        P(L(ctx, { fr: "Je vous remercie de m'en accuser réception.", nl: "Gelieve mij de ontvangst ervan te bevestigen." })),
      ];
    },
    alertes: (d, ctx) => {
      const limite = plusMois(d.date_echeance, -3);
      return avant(limite, ctx.date)
        ? [ctx.u("La lettre doit être envoyée au moins 3 mois avant l'échéance (au plus tard le {date}). Sinon, le contrat est en principe reconduit pour un an.", { date: ctx.du(limite) })]
        : [];
    },
    infos: (d, ctx) => {
      const limite = plusMois(d.date_echeance, -3);
      return limite && !avant(limite, ctx.date) ? [ctx.u("Envoyez la lettre en recommandé au plus tard le {date}.", { date: ctx.du(limite) })] : [];
    },
    page: {
      intro: "En Belgique, la plupart des assurances se renouvellent chaque année. Pour en sortir, il faut résilier au moins 3 mois avant l'échéance. Générez votre lettre et vérifiez la date limite.",
      conseils: [
        ["Délai", "Au moins 3 mois avant la date d'échéance annuelle, par envoi recommandé (ou exploit d'huissier, ou remise contre récépissé)."],
        ["Après un sinistre", "Vous pouvez aussi résilier après un sinistre, dans le mois qui suit le paiement ou le refus d'indemnisation."],
        ["Assurance obligatoire", "Pour l'assurance auto (RC), vérifiez d'être assuré ailleurs avant la fin de l'ancien contrat."],
      ],
    },
  },

  // ================================================================ LOGEMENT
  {
    id: "be-renon-bail",
    categorie: "Logement",
    titre: "Donner son renon (préavis du locataire)",
    court: "Renon du bail (locataire)",
    icone: "🏠",
    champs: [
      ...EXPEDITEUR.map((c) => (c.id === "adresse" ? { ...c, aide: "Adresse du logement que vous quittez" } : c)),
      ...destinataire("Propriétaire ou agence", "Nom du bailleur ou de l'agence qui gère le logement", "manuel"),
      { id: "region", label: "Région du logement", type: "select", groupe: "Votre location",
        options: opt(["bruxelles", "Bruxelles"], ["wallonie", "Wallonie"], ["flandre", "Flandre"]) },
      { id: "type_bail", label: "Type de bail", type: "select", groupe: "Votre location",
        options: opt(["neuf", "Bail de résidence principale de 9 ans"], ["court", "Bail de courte durée (3 ans maximum)"]) },
      { id: "date_bail", label: "Date de début du bail", type: "date", requis: true, groupe: "Votre location" },
      { id: "loyer", label: "Loyer mensuel (€, facultatif)", max: 12, groupe: "Votre location", aide: "Pour estimer l'indemnité éventuelle" },
      ...FIN,
    ],
    objet: (d, ctx) => L(ctx, { fr: "Renon du bail — préavis de trois mois", nl: "Opzegging van de huurovereenkomst — opzeggingstermijn van drie maanden" }),
    references: (d, ctx) => [ref(L(ctx, { fr: "Logement", nl: "Woning" }), `${d.adresse}, ${d.cp} ${d.ville}`)],
    corps: (d, ctx) => {
      const p = preavisBail(d, ctx.date);
      const cadre = {
        bruxelles: { fr: "au Code bruxellois du Logement", nl: "de Brusselse Huisvestingscode" },
        wallonie: { fr: "au décret wallon du 15 mars 2018 relatif au bail d'habitation", nl: "het Waals decreet van 15 maart 2018 betreffende de woninghuurovereenkomst" },
        flandre: { fr: "au décret flamand du 9 novembre 2018 relatif à la location de logements (Vlaams Woninghuurdecreet)", nl: "het Vlaams Woninghuurdecreet van 9 november 2018" },
      }[d.region || "bruxelles"];
      const annee = { 1: { fr: "première", nl: "eerste" }, 2: { fr: "deuxième", nl: "tweede" }, 3: { fr: "troisième", nl: "derde" } }[p.annee];
      return [
        P(L(ctx, {
          fr: `Par la présente, je vous notifie mon renon pour le logement que je loue, situé ${d.adresse}, ${d.cp} ${d.ville}, en vertu du bail ayant pris cours le ${de(ctx, d.date_bail)}.`,
          nl: `Hierbij zeg ik de huurovereenkomst op voor de woning die ik huur te ${d.adresse}, ${d.cp} ${d.ville}, op grond van de huurovereenkomst die is ingegaan op ${de(ctx, d.date_bail)}.`,
        })),
        J(L(ctx, {
          fr: `Conformément ${cadre.fr}, je vous donne un préavis de trois mois. Celui-ci prend cours le premier jour du mois qui suit la présente notification, soit le ${de(ctx, p.debut)}, et prendra fin le ${de(ctx, p.fin)}.`,
          nl: `Overeenkomstig ${cadre.nl} geef ik u een opzeggingstermijn van drie maanden. Deze termijn gaat in op de eerste dag van de maand volgend op deze opzegging, namelijk op ${de(ctx, p.debut)}, en eindigt op ${de(ctx, p.fin)}.`,
        })),
        d.type_bail === "court"
          ? J(L(ctx, {
            fr: "S'agissant d'un bail de courte durée, je vous serai redevable de l'indemnité prévue par la réglementation régionale.",
            nl: "Aangezien het om een huurovereenkomst van korte duur gaat, ben ik u de vergoeding verschuldigd die de gewestelijke regelgeving voorziet.",
          }))
          : p.mois
            ? J(L(ctx, {
              fr: `Le bail prenant fin au cours de sa ${annee.fr} année, je vous serai redevable de l'indemnité légale de ${p.mois} mois de loyer.`,
              nl: `Aangezien de huurovereenkomst eindigt tijdens het ${annee.nl} jaar, ben ik u de wettelijke vergoeding van ${p.mois} maand(en) huur verschuldigd.`,
            }))
            : null,
        P(L(ctx, {
          fr: "Je vous propose de convenir d'une date pour l'état des lieux de sortie et la remise des clés, et vous remercie de libérer ensuite la garantie locative.",
          nl: "Ik stel voor om samen een datum af te spreken voor de uittredende plaatsbeschrijving en de overhandiging van de sleutels, en vraag u om daarna de huurwaarborg vrij te geven.",
        })),
      ];
    },
    infos: (d, ctx) => {
      const p = preavisBail(d, ctx.date);
      const r = [ctx.u("Préavis de 3 mois : si la lettre est envoyée ce mois-ci, il court du {debut} au {fin}. Envoyez-la avant la fin du mois.",
        { debut: ctx.du(p.debut), fin: ctx.du(p.fin) })];
      const loyer = parseFloat(String(d.loyer || "").replace(",", "."));
      if (d.type_bail === "court") {
        r.push(ctx.u("Bail de courte durée : une indemnité est due (en général 1 mois de loyer à Bruxelles et en Wallonie ; en Flandre, elle dépend de l'année en cours). Vérifiez votre situation."));
      } else if (p.mois) {
        r.push(ctx.u("Indemnité due au propriétaire : {mois} mois de loyer, car le bail prend fin pendant ses 3 premières années.", { mois: p.mois })
          + (loyer > 0 ? ` (≈ ${(loyer * p.mois).toFixed(0)} €)` : ""));
      } else if (d.date_bail) {
        r.push(ctx.u("Aucune indemnité : le bail aura plus de 3 ans à la fin du préavis."));
      }
      return r;
    },
    page: {
      intro: "Vous quittez votre logement en Belgique ? Le préavis du locataire est de 3 mois et commence le 1er du mois suivant. La lettre calcule les dates et l'indemnité éventuelle (Bruxelles, Wallonie, Flandre).",
      conseils: [
        ["Comment l'envoyer", "Par envoi recommandé, de préférence. Le préavis commence le premier jour du mois qui suit l'envoi."],
        ["Indemnité (bail de 9 ans)", "Si le bail prend fin pendant la 1re, 2e ou 3e année : 3, 2 ou 1 mois de loyer. Ensuite, aucune indemnité."],
        ["Bail de courte durée", "Le locataire peut aussi y mettre fin avec 3 mois de préavis, moyennant une indemnité qui dépend de la région."],
        ["Plusieurs locataires", "Si vous êtes plusieurs à avoir signé le bail, chacun doit signer le renon."],
      ],
    },
  },
  {
    id: "be-garantie-locative",
    categorie: "Logement",
    titre: "Récupérer sa garantie locative",
    court: "Récupérer sa garantie locative",
    icone: "💶",
    champs: [
      ...EXPEDITEUR.map((c) => (c.id === "adresse" ? { ...c, aide: "Votre NOUVELLE adresse" } : c)),
      ...destinataire("Propriétaire ou agence", "Nom du bailleur ou de l'agence", "manuel"),
      { id: "adresse_logement", label: "Adresse du logement quitté", requis: true, groupe: "Le logement" },
      { id: "date_cles", label: "Date de remise des clés", type: "date", requis: true, groupe: "Le logement" },
      { id: "montant", label: "Montant de la garantie (€)", requis: true, max: 12, groupe: "Le logement" },
      { id: "conforme", label: "État des lieux de sortie", type: "select", groupe: "Le logement",
        options: opt(["oui", "Sans dégâts constatés"], ["non", "Avec des remarques"]) },
      ...FIN,
    ],
    objet: (d, ctx) => L(ctx, { fr: "Libération de ma garantie locative", nl: "Vrijgave van mijn huurwaarborg" }),
    references: (d, ctx) => [ref(L(ctx, { fr: "Logement", nl: "Woning" }), d.adresse_logement)],
    corps: (d, ctx) => [
      P(L(ctx, {
        fr: `J'ai quitté le logement situé ${d.adresse_logement} et vous en ai remis les clés le ${de(ctx, d.date_cles)}. L'état des lieux de sortie ${d.conforme === "non" ? "comporte des remarques, que je suis prêt(e) à examiner avec vous sur la base de justificatifs" : "n'a révélé aucun dégât locatif"}.`,
        nl: `Ik heb de woning te ${d.adresse_logement} verlaten en u de sleutels overhandigd op ${de(ctx, d.date_cles)}. De uittredende plaatsbeschrijving ${d.conforme === "non" ? "bevat opmerkingen, die ik met u wil bespreken op basis van bewijsstukken" : "vermeldt geen huurschade"}.`,
      })),
      J(L(ctx, {
        fr: `La garantie locative de ${d.montant} € sert uniquement à couvrir les obligations du locataire. En l'absence de dégâts ou de loyers impayés, elle doit m'être restituée. Lorsqu'elle est placée sur un compte bloqué, elle ne peut être libérée qu'avec l'accord écrit des deux parties ou sur décision du juge de paix.`,
        nl: `De huurwaarborg van ${d.montant} € dient uitsluitend tot zekerheid van de verplichtingen van de huurder. Bij gebrek aan schade of onbetaalde huur moet hij mij worden terugbetaald. Wanneer hij op een geblokkeerde rekening staat, kan hij enkel worden vrijgegeven met het schriftelijk akkoord van beide partijen of op grond van een beslissing van de vrederechter.`,
      })),
      P(L(ctx, {
        fr: "Je vous demande donc de donner votre accord à la libération de la garantie, en signant le document de libération auprès de la banque, dans les quinze jours de la réception de la présente.",
        nl: "Ik verzoek u daarom om binnen vijftien dagen na ontvangst van deze brief in te stemmen met de vrijgave van de waarborg door het vrijgavedocument bij de bank te ondertekenen.",
      })),
      J(L(ctx, {
        fr: "À défaut, je me réserve le droit de saisir le juge de paix.",
        nl: "Bij gebrek daaraan behoud ik mij het recht voor de zaak aan de vrederechter voor te leggen.",
      })),
    ],
    page: {
      intro: "Votre ancien propriétaire ne libère pas votre garantie locative ? Demandez-lui par écrit de signer la libération du compte bloqué.",
      conseils: [
        ["Compte bloqué", "La banque ne libère la garantie qu'avec l'accord écrit du locataire et du propriétaire, ou sur décision du juge de paix."],
        ["État des lieux", "Un état des lieux de sortie fait ensemble évite les contestations. Le propriétaire ne peut retenir que des montants justifiés."],
        ["Sans réponse ?", "Le juge de paix peut ordonner la libération de la garantie. La procédure est simple et peu coûteuse."],
      ],
    },
  },

  // ================================================================ ACHATS
  {
    id: "be-retractation",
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
    objet: (d, ctx) => L(ctx, {
      fr: `Exercice de mon droit de rétractation${d.num_commande ? ` — commande n° ${d.num_commande}` : ""}`,
      nl: `Uitoefening van mijn herroepingsrecht${d.num_commande ? ` — bestelling nr. ${d.num_commande}` : ""}`,
    }),
    references: (d, ctx) => [ref(L(ctx, { fr: "Commande n°", nl: "Bestelnummer" }), d.num_commande)],
    corps: (d, ctx) => [
      P(L(ctx, {
        fr: `Par la présente, je vous notifie ma décision de me rétracter du contrat portant sur ${d.nature === "service" ? "la prestation de services" : "la vente du bien"} ci-dessous :`,
        nl: `Hierbij deel ik u mee dat ik mijn herroepingsrecht uitoefen voor de overeenkomst betreffende ${d.nature === "service" ? "de onderstaande dienstverlening" : "de verkoop van het onderstaande goed"}:`,
      })),
      P(d.articles),
      P(L(ctx, {
        fr: `Commandé le ${de(ctx, d.date_commande)}${d.nature !== "service" && d.date_reception ? `, reçu le ${de(ctx, d.date_reception)}` : ""}.`,
        nl: `Besteld op ${de(ctx, d.date_commande)}${d.nature !== "service" && d.date_reception ? `, ontvangen op ${de(ctx, d.date_reception)}` : ""}.`,
      })),
      J(L(ctx, {
        fr: "Conformément aux articles VI.47 et suivants du Code de droit économique, je vous remercie de me rembourser la totalité des sommes versées, y compris les frais de livraison initiaux, au plus tard dans les quatorze jours suivant la réception de la présente.",
        nl: "Overeenkomstig de artikelen VI.47 en volgende van het Wetboek van economisch recht verzoek ik u mij alle betaalde bedragen, met inbegrip van de initiële leveringskosten, terug te betalen uiterlijk binnen veertien dagen na ontvangst van deze brief.",
      })),
      d.nature !== "service" ? P(L(ctx, {
        fr: "Je vous remercie de m'indiquer comment vous renvoyer le bien.",
        nl: "Gelieve mij mee te delen hoe ik het goed kan terugsturen.",
      })) : null,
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
      intro: "Achat en ligne, par téléphone ou lors d'une visite à domicile : vous avez 14 jours pour changer d'avis. Générez votre lettre de rétractation.",
      conseils: [
        ["Délai", "14 jours à partir de la réception du produit, ou de la conclusion du contrat pour un service."],
        ["Remboursement", "Sous 14 jours, frais de livraison initiaux compris. Le vendeur peut attendre d'avoir récupéré le produit."],
        ["Exceptions", "Pas de rétractation pour certains biens : produits personnalisés, denrées périssables, contenus numériques déjà téléchargés avec votre accord…"],
        ["Achat en magasin", "Il n'y a pas de droit de rétractation légal pour un achat en magasin (sauf geste commercial du vendeur)."],
      ],
    },
  },
  {
    id: "be-garantie-conformite",
    categorie: "Achats",
    titre: "Faire jouer la garantie légale de 2 ans",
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
        options: opt(["reparation", "La réparation"], ["remplacement", "Le remplacement"]) },
      ...FIN,
    ],
    objet: (d, ctx) => L(ctx, { fr: "Mise en œuvre de la garantie légale", nl: "Beroep op de wettelijke garantie" }),
    references: (d, ctx) => [ref(L(ctx, { fr: "Commande / facture n°", nl: "Bestelling / factuur nr." }), d.num_commande)],
    corps: (d, ctx) => {
      const sol = d.solution === "remplacement" ? { fr: "le remplacement", nl: "de vervanging" } : { fr: "la réparation", nl: "de herstelling" };
      return [
        P(L(ctx, {
          fr: `Le ${de(ctx, d.date_achat)}, j'ai acheté auprès de vous le produit suivant : ${d.produit}${d.num_commande ? ` (commande ou facture n° ${d.num_commande})` : ""}.`,
          nl: `Op ${de(ctx, d.date_achat)} kocht ik bij u het volgende product: ${d.produit}${d.num_commande ? ` (bestelling of factuur nr. ${d.num_commande})` : ""}.`,
        })),
        P(L(ctx, { fr: `Ce produit présente le défaut suivant : ${d.defaut}`, nl: `Dit product vertoont het volgende gebrek: ${d.defaut}` })),
        J(L(ctx, {
          fr: "Conformément aux articles 1649bis et suivants du Code civil, le vendeur répond envers le consommateur de tout défaut de conformité qui existe lors de la délivrance du bien et qui apparaît dans un délai de deux ans à compter de celle-ci.",
          nl: "Overeenkomstig de artikelen 1649bis en volgende van het Burgerlijk Wetboek is de verkoper jegens de consument aansprakelijk voor elk gebrek aan overeenstemming dat bestaat bij de levering van het goed en zich manifesteert binnen een termijn van twee jaar vanaf de levering.",
        })),
        J(L(ctx, {
          fr: `Je vous demande donc ${sol.fr} du produit, sans frais pour moi et dans un délai raisonnable. À défaut, je me réserve le droit de demander une réduction du prix ou la résolution de la vente.`,
          nl: `Ik verzoek u daarom om ${sol.nl} van het product, kosteloos en binnen een redelijke termijn. Zo niet behoud ik mij het recht voor een prijsvermindering of de ontbinding van de koop te vragen.`,
        })),
        P(L(ctx, { fr: "Vous trouverez ci-joint une copie de ma facture.", nl: "In bijlage vindt u een kopie van mijn factuur." })),
      ];
    },
    pj: (d, ctx) => [L(ctx, { fr: "Copie de la facture ou du ticket de caisse", nl: "Kopie van de factuur of het kasticket" })],
    alertes: (d, ctx) => avant(plusMois(d.date_achat, 24), ctx.date)
      ? [ctx.u("L'achat date de plus de 2 ans : la garantie légale ne s'applique plus en principe.")]
      : [],
    page: {
      intro: "Produit en panne ou qui ne fonctionne pas comme prévu ? En Belgique, le vendeur doit le réparer ou le remplacer gratuitement pendant 2 ans. Générez votre lettre.",
      conseils: [
        ["Qui contacter", "Le vendeur, pas le fabricant : c'est lui qui vous doit la garantie légale."],
        ["Durée", "2 ans à compter de la livraison pour un bien neuf. Pour un bien d'occasion, le vendeur peut la réduire à 1 an au minimum, si c'est écrit."],
        ["Gratuit", "Réparation ou remplacement sans frais pour vous. Sinon : réduction du prix ou annulation de la vente."],
      ],
    },
  },
];

/** Préavis de 3 mois du locataire (Belgique) et indemnité éventuelle pour un bail de 9 ans. */
export function preavisBail(d, dateLettre) {
  const debut = moisSuivant(dateLettre);
  const fin = plusJours(plusMois(debut, 3), -1);
  let mois = 0, annee = 0;
  if (d.type_bail !== "court" && d.date_bail && fin) {
    for (const a of [1, 2, 3]) {
      if (avant(fin, plusMois(d.date_bail, 12 * a))) { annee = a; mois = 4 - a; break; }
    }
  }
  return { debut, fin, mois, annee };
}
