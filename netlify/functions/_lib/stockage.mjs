// Stockage des commandes et des fichiers : Netlify Blobs (privé), ou mémoire pour les tests.
import { getStore } from "@netlify/blobs";

const memoire = globalThis.__STOCKAGE_TEST__;

export function magasin(nom) {
  if (memoire) {
    memoire[nom] ??= new Map();
    const m = memoire[nom];
    return {
      get: async (k, o) => (m.has(k) ? (o?.type === "json" ? JSON.parse(m.get(k)) : m.get(k)) : null),
      set: async (k, v) => void m.set(k, v),
      setJSON: async (k, v) => void m.set(k, JSON.stringify(v)),
    };
  }
  return getStore({ name: nom, consistency: "strong" });
}

export const commandes = () => magasin("commandes");
export const fichiers = () => magasin("fichiers");
