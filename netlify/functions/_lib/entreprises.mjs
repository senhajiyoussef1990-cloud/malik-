// Entreprises qui ont leur propre page (« Résilier Proximus », « KPN opzeggen »…).
// La lettre est la même que la lettre générale, avec l'entreprise et son adresse déjà remplies.
//
// Sources des adresses (relevées en décembre 2026, à revérifier une fois par an) :
//  - source "resiliation" : adresse donnée par l'entreprise elle-même pour les résiliations
//    (France : liste de annuaire.mjs ; Pays-Bas : pages « opzeggen » de KPN, Ziggo et Odido) ;
//  - source "siege" : siège social au registre officiel (Belgique : BCE ; France : annuaire
//    des entreprises de l'État). Une lettre envoyée au siège social est valable.
// En cas de doute sur une adresse, ne pas ajouter l'entreprise.

import { ANNUAIRE } from "./annuaire.mjs";

const connue = (nom) => {
  const e = ANNUAIRE.find((x) => x.nom === nom);
  if (!e) throw new Error(`absente de l'annuaire : ${nom}`);
  return { service: e.service, adresse: e.adresse, cp: e.cp, ville: e.ville, source: "resiliation" };
};
const siege = (adresse, cp, ville, registre) => ({ service: "", adresse, cp, ville, source: "siege", registre });

export const ENTREPRISES = [
  // ---------------------------------------------------------------- France
  { id: "bouygues-telecom-box", pays: "fr", lettre: "box-internet", nom: "Bouygues Telecom", titre: "Bouygues Telecom (Bbox)", ...connue("Bouygues Telecom") },
  { id: "bouygues-telecom-forfait", pays: "fr", lettre: "forfait-mobile", nom: "Bouygues Telecom", titre: "Bouygues Telecom (mobile)", ...connue("Bouygues Telecom") },
  { id: "sfr-box", pays: "fr", lettre: "box-internet", nom: "SFR", titre: "SFR (box)", ...connue("SFR") },
  { id: "sfr-forfait", pays: "fr", lettre: "forfait-mobile", nom: "SFR", titre: "SFR (mobile)", ...connue("SFR") },
  { id: "free-box", pays: "fr", lettre: "box-internet", nom: "Free", titre: "Freebox", ...connue("Free") },
  { id: "free-mobile", pays: "fr", lettre: "forfait-mobile", nom: "Free Mobile", titre: "Free Mobile", ...connue("Free") },
  { id: "orange-box", pays: "fr", lettre: "box-internet", nom: "Orange", titre: "Orange (Livebox)", ...siege("111 Quai du Président Roosevelt", "92130", "Issy-les-Moulineaux", "SIRENE") },
  { id: "orange-forfait", pays: "fr", lettre: "forfait-mobile", nom: "Orange", titre: "Orange (mobile)", ...siege("111 Quai du Président Roosevelt", "92130", "Issy-les-Moulineaux", "SIRENE") },
  { id: "sosh", pays: "fr", lettre: "forfait-mobile", nom: "Sosh", titre: "Sosh", ...connue("Sosh (Orange)") },
  { id: "edf", pays: "fr", lettre: "electricite-gaz", nom: "EDF", titre: "EDF", ...connue("EDF") },
  { id: "engie", pays: "fr", lettre: "electricite-gaz", nom: "Engie", titre: "Engie", ...connue("Engie") },
  { id: "totalenergies", pays: "fr", lettre: "electricite-gaz", nom: "TotalEnergies", titre: "TotalEnergies", ...connue("TotalEnergies") },
  { id: "basic-fit", pays: "fr", lettre: "salle-de-sport", nom: "Basic-Fit", titre: "Basic-Fit", ...connue("Basic-Fit") },
  { id: "canal-plus", pays: "fr", lettre: "abonnement", nom: "Canal+", titre: "Canal+", ...siege("50 Rue Camille Desmoulins", "92130", "Issy-les-Moulineaux", "SIRENE") },
  { id: "axa", pays: "fr", lettre: "assurance-echeance", nom: "AXA France", titre: "AXA", ...siege("313 Terrasses de l'Arche", "92000", "Nanterre", "SIRENE") },
  { id: "maif", pays: "fr", lettre: "assurance-echeance", nom: "MAIF", titre: "MAIF", ...siege("200 Avenue Salvador Allende", "79000", "Niort", "SIRENE") },
  { id: "macif", pays: "fr", lettre: "assurance-echeance", nom: "Macif", titre: "Macif", ...siege("1 Rue Jacques Vandier", "79000", "Niort", "SIRENE") },
  { id: "allianz", pays: "fr", lettre: "assurance-echeance", nom: "Allianz IARD", titre: "Allianz", ...siege("1 Cours Michelet, CS 30051", "92800", "Puteaux", "SIRENE") },
  { id: "matmut", pays: "fr", lettre: "assurance-echeance", nom: "Matmut", titre: "Matmut", ...siege("66 Rue de Sotteville", "76100", "Rouen", "SIRENE") },
  { id: "mma", pays: "fr", lettre: "assurance-echeance", nom: "MMA IARD", titre: "MMA", ...siege("160 Rue Henri Champion", "72100", "Le Mans", "SIRENE") },
  { id: "harmonie-mutuelle", pays: "fr", lettre: "mutuelle", nom: "Harmonie Mutuelle", titre: "Harmonie Mutuelle", ...siege("143 Rue Blomet", "75015", "Paris", "SIRENE") },
  { id: "mgen", pays: "fr", lettre: "mutuelle", nom: "MGEN", titre: "MGEN", ...siege("3 Square Max Hymans", "75015", "Paris", "SIRENE") },

  // ---------------------------------------------------------------- Belgique (registre BCE)
  { id: "proximus", pays: "be", lettre: "be-telecom", nom: "Proximus", titre: "Proximus", ...siege("Boulevard du Roi Albert II 27", "1030", "Schaerbeek", "BCE") },
  { id: "telenet", pays: "be", lettre: "be-telecom", nom: "Telenet", titre: "Telenet", ...siege("Liersesteenweg 4", "2800", "Mechelen", "BCE") },
  { id: "orange-belgium", pays: "be", lettre: "be-telecom", nom: "Orange Belgium", titre: "Orange Belgium", ...siege("Avenue du Bourget 3", "1140", "Evere", "BCE") },
  { id: "engie-belgique", pays: "be", lettre: "be-energie", nom: "ENGIE Electrabel", titre: "ENGIE", ...siege("Boulevard Simon Bolivar 36", "1000", "Bruxelles", "BCE") },
  { id: "luminus", pays: "be", lettre: "be-energie", nom: "Luminus", titre: "Luminus", ...siege("Boulevard du Roi Albert II 7", "1210", "Saint-Josse-ten-Noode", "BCE") },
  { id: "totalenergies-belgique", pays: "be", lettre: "be-energie", nom: "TotalEnergies Power & Gas Belgium", titre: "TotalEnergies", ...siege("Rue Saint-Laurent 54", "4000", "Liège", "BCE") },
  { id: "eneco-belgique", pays: "be", lettre: "be-energie", nom: "Eneco Belgium", titre: "Eneco", ...siege("Blarenberglaan 2C", "2800", "Mechelen", "BCE") },
  { id: "bolt", pays: "be", lettre: "be-energie", nom: "Bolt Energie", titre: "Bolt", ...siege("Boulevard Saint-Lazare 4 bte 10", "1210", "Saint-Josse-ten-Noode", "BCE") },
  { id: "basic-fit-belgique", pays: "be", lettre: "be-salle-de-sport", nom: "Basic-Fit Belgium", titre: "Basic-Fit", ...siege("Avenue du Laerbeek 125", "1090", "Jette", "BCE") },
  { id: "jims", pays: "be", lettre: "be-salle-de-sport", nom: "Jims", titre: "Jims", ...siege("Edingensesteenweg 196", "1500", "Halle", "BCE") },
  { id: "ag-insurance", pays: "be", lettre: "be-assurance", nom: "AG Insurance", titre: "AG Insurance", ...siege("Boulevard Emile Jacqmain 53", "1000", "Bruxelles", "BCE") },
  { id: "ethias", pays: "be", lettre: "be-assurance", nom: "Ethias", titre: "Ethias", ...siege("Voie Gisèle Halimi 10", "4000", "Liège", "BCE") },
  { id: "axa-belgium", pays: "be", lettre: "be-assurance", nom: "AXA Belgium", titre: "AXA Belgium", ...siege("Place du Trône 1", "1000", "Bruxelles", "BCE") },
  { id: "kbc-assurances", pays: "be", lettre: "be-assurance", nom: "KBC Assurances", titre: "KBC Assurances", ...siege("Professor Van Overstraetenplein 2", "3000", "Leuven", "BCE") },
  { id: "baloise", pays: "be", lettre: "be-assurance", nom: "Baloise Belgium", titre: "Baloise", ...siege("Posthofbrug 16", "2600", "Antwerpen", "BCE") },
  { id: "pv-assurances", pays: "be", lettre: "be-assurance", nom: "P&V Assurances", titre: "P&V", ...siege("Rue Royale 151", "1210", "Saint-Josse-ten-Noode", "BCE") },

  // ---------------------------------------------------------------- Pays-Bas (adresses « opzeggen » officielles)
  { id: "kpn", pays: "nl", lettre: "nl-telecom", nom: "KPN", titre: "KPN", service: "KPN Klantenservice, t.a.v. Opzeggen", adresse: "Postbus 235", cp: "2400 AE", ville: "Alphen aan den Rijn", source: "resiliation" },
  { id: "ziggo", pays: "nl", lettre: "nl-telecom", nom: "Ziggo B.V.", titre: "Ziggo", service: "", adresse: "Postbus 43048", cp: "3540 AA", ville: "Utrecht", source: "resiliation" },
  { id: "odido", pays: "nl", lettre: "nl-telecom", nom: "Odido Netherlands B.V.", titre: "Odido", service: "", adresse: "Postbus 16272", cp: "2500 BG", ville: "Den Haag", source: "resiliation" },
  { id: "basic-fit-nederland", pays: "nl", lettre: "nl-sportschool", nom: "Basic-Fit", titre: "Basic-Fit", service: "", adresse: "Postbus 3124", cp: "2130 KC", ville: "Hoofddorp", source: "resiliation" },
];

