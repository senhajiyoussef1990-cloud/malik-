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
  { id: "la-poste-mobile", pays: "fr", lettre: "forfait-mobile", nom: "La Poste Telecom", titre: "La Poste Mobile", ...siege("855 Avenue Roger Salengro", "92370", "Chaville", "SIRENE") },
  { id: "prixtel", pays: "fr", lettre: "forfait-mobile", nom: "Prixtel", titre: "Prixtel", ...siege("389 Avenue du Club Hippique", "13090", "Aix-en-Provence", "SIRENE") },
  { id: "coriolis", pays: "fr", lettre: "forfait-mobile", nom: "Coriolis Telecom", titre: "Coriolis Télécom", ...siege("16 Rue du Général Alain de Boissieu", "75015", "Paris", "SIRENE") },
  { id: "ekwateur", pays: "fr", lettre: "electricite-gaz", nom: "Ekwateur", titre: "Ekwateur", ...siege("79 Rue de Clichy", "75009", "Paris", "SIRENE") },
  { id: "mint-energie", pays: "fr", lettre: "electricite-gaz", nom: "Mint Énergie", titre: "Mint Énergie", ...siege("CS 40900, 52 Rue d'Odin", "34000", "Montpellier", "SIRENE") },
  { id: "ohm-energie", pays: "fr", lettre: "electricite-gaz", nom: "OHM Énergie", titre: "OHM Énergie", ...siege("Immeuble Equinoxe, 174 Avenue de France", "75013", "Paris", "SIRENE") },
  { id: "octopus-energy", pays: "fr", lettre: "electricite-gaz", nom: "Octopus Energy France", titre: "Octopus Energy", ...siege("87 Rue de Richelieu", "75002", "Paris", "SIRENE") },
  { id: "eni-plenitude", pays: "fr", lettre: "electricite-gaz", nom: "Eni Plenitude France", titre: "Eni Plenitude", ...siege("30-32 Rue Victor Hugo", "92300", "Levallois-Perret", "SIRENE") },
  { id: "deezer", pays: "fr", lettre: "abonnement", nom: "Deezer", titre: "Deezer", ...siege("24 Rue de Calais", "75009", "Paris", "SIRENE") },
  { id: "gmf", pays: "fr", lettre: "assurance-echeance", nom: "GMF Assurances", titre: "GMF", ...siege("148 Rue Anatole France", "92300", "Levallois-Perret", "SIRENE") },
  { id: "generali", pays: "fr", lettre: "assurance-echeance", nom: "Generali IARD", titre: "Generali", ...siege("89 Rue Taitbout", "75009", "Paris", "SIRENE") },
  { id: "pacifica", pays: "fr", lettre: "assurance-echeance", nom: "Pacifica", titre: "Pacifica (Crédit Agricole)", ...siege("8-10 Boulevard de Vaugirard", "75015", "Paris", "SIRENE") },
  { id: "maaf", pays: "fr", lettre: "assurance-echeance", nom: "MAAF Assurances SA", titre: "MAAF", ...siege("Chaban", "79180", "Chauray", "SIRENE") },
  { id: "leocare", pays: "fr", lettre: "assurance-echeance", nom: "Leocare", titre: "Leocare", ...siege("16 Esplanade du Champ de Mars", "35000", "Rennes", "SIRENE") },
  { id: "malakoff-humanis", pays: "fr", lettre: "mutuelle", nom: "Malakoff Humanis Mutuelle", titre: "Malakoff Humanis", ...siege("21 Rue Laffitte", "75009", "Paris", "SIRENE") },
  { id: "mutuelle-generale", pays: "fr", lettre: "mutuelle", nom: "La Mutuelle Générale", titre: "La Mutuelle Générale", ...siege("1 Rue Brillat-Savarin", "75013", "Paris", "SIRENE") },
  { id: "mutuelle-mieux-etre", pays: "fr", lettre: "mutuelle", nom: "Mutuelle Mieux-Être", titre: "Mutuelle Mieux-Être", ...siege("171 Avenue Ledru-Rollin", "75011", "Paris", "SIRENE") },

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
  { id: "mobile-vikings", pays: "be", lettre: "be-telecom", nom: "Mobile Vikings", titre: "Mobile Vikings", ...siege("Kempische Steenweg 309 bus 1", "3500", "Hasselt", "BCE") },
  { id: "lycamobile-belgique", pays: "be", lettre: "be-telecom", nom: "Lycamobile Belgium", titre: "Lycamobile", ...siege("Hermesstraat 8C", "1930", "Zaventem", "BCE") },
  { id: "octa-plus", pays: "be", lettre: "be-energie", nom: "Octa+ Energie", titre: "Octa+", ...siege("Avenue Général Baron Empain 21", "1150", "Woluwe-Saint-Pierre", "BCE") },
  { id: "energie-be", pays: "be", lettre: "be-energie", nom: "Energie.be", titre: "Energie.be", ...siege("Boulevard du Roi Albert II 7", "1210", "Saint-Josse-ten-Noode", "BCE") },
  { id: "dats-24", pays: "be", lettre: "be-energie", nom: "DATS 24", titre: "DATS 24", ...siege("Edingensesteenweg 249", "1500", "Halle", "BCE") },
  { id: "frank-energie", pays: "be", lettre: "be-energie", nom: "Frank Energie België", titre: "Frank Energie", ...siege("Lange Lozanastraat 142 bus 2", "2018", "Antwerpen", "BCE") },
  { id: "wase-wind", pays: "be", lettre: "be-energie", nom: "Wase Wind", titre: "Wase Wind", ...siege("Samelstraat 21A", "9170", "Sint-Gillis-Waas", "BCE") },
  { id: "belfius-assurances", pays: "be", lettre: "be-assurance", nom: "Belfius Assurances", titre: "Belfius Assurances", ...siege("Place Charles Rogier 11", "1210", "Saint-Josse-ten-Noode", "BCE") },
  { id: "allianz-benelux", pays: "be", lettre: "be-assurance", nom: "Allianz Benelux", titre: "Allianz", ...siege("Boulevard du Roi Albert II 32", "1000", "Bruxelles", "BCE") },
  { id: "federale-assurance", pays: "be", lettre: "be-assurance", nom: "Fédérale Assurance", titre: "Fédérale Assurance", ...siege("Rue de l'Etuve 12", "1000", "Bruxelles", "BCE") },
  { id: "dkv-belgium", pays: "be", lettre: "be-assurance", nom: "DKV Belgium", titre: "DKV", ...siege("Rue de Loxum 25", "1000", "Bruxelles", "BCE") },
  { id: "argenta-assurances", pays: "be", lettre: "be-assurance", nom: "Argenta Assuranties", titre: "Argenta Assurances", ...siege("Belgiëlei 49-53", "2018", "Antwerpen", "BCE") },
  { id: "nn-insurance-belgium", pays: "be", lettre: "be-assurance", nom: "NN Insurance Belgium", titre: "NN", ...siege("Avenue Fonsny 38", "1060", "Saint-Gilles", "BCE") },
  { id: "yuzzu", pays: "be", lettre: "be-assurance", nom: "Yuzzu", titre: "Yuzzu", ...siege("Boulevard du Régent 7", "1000", "Bruxelles", "BCE") },

  // ---------------------------------------------------------------- Pays-Bas (adresses « opzeggen » officielles)
  { id: "kpn", pays: "nl", lettre: "nl-telecom", nom: "KPN", titre: "KPN", service: "KPN Klantenservice, t.a.v. Opzeggen", adresse: "Postbus 235", cp: "2400 AE", ville: "Alphen aan den Rijn", source: "resiliation" },
  { id: "ziggo", pays: "nl", lettre: "nl-telecom", nom: "Ziggo B.V.", titre: "Ziggo", service: "", adresse: "Postbus 43048", cp: "3540 AA", ville: "Utrecht", source: "resiliation" },
  { id: "odido", pays: "nl", lettre: "nl-telecom", nom: "Odido Netherlands B.V.", titre: "Odido", service: "", adresse: "Postbus 16272", cp: "2500 BG", ville: "Den Haag", source: "resiliation" },
  { id: "basic-fit-nederland", pays: "nl", lettre: "nl-sportschool", nom: "Basic-Fit", titre: "Basic-Fit", service: "", adresse: "Postbus 3124", cp: "2130 KC", ville: "Hoofddorp", source: "resiliation" },
];

