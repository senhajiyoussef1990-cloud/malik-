// Stockage des commandes : Netlify Blobs (privé), ou mémoire pour les tests.
import { getStore } from "@netlify/blobs";

export const CONSERVATION_JOURS = 30;   // données personnelles effacées après ce délai
export const MAX_TELECHARGEMENTS = 10;

export function magasin(nom) {
  const memoire = globalThis.__STOCKAGE_TEST__;
  if (memoire) {
    memoire[nom] ??= new Map();
    const m = memoire[nom];
    return {
      get: async (k, o) => (m.has(k) ? (o?.type === "json" ? JSON.parse(m.get(k)) : m.get(k)) : null),
      set: async (k, v) => void m.set(k, v),
      setJSON: async (k, v) => void m.set(k, JSON.stringify(v)),
      delete: async (k) => void m.delete(k),
      list: async () => ({ blobs: [...m.keys()].map((key) => ({ key })) }),
    };
  }
  return getStore({ name: nom, consistency: "strong" });
}

export const commandes = () => magasin("commandes");
