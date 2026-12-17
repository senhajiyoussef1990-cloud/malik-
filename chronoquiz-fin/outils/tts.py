import sys, certifi
certifi.where = lambda: "/root/.ccr/ca-bundle.crt"
import asyncio, edge_tts
async def go(t, out): await edge_tts.Communicate(t, "fr-FR-HenriNeural").save(out)
asyncio.run(go(sys.argv[1], sys.argv[2]))
