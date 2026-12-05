#!/usr/bin/env python3
"""Concorrenza locale da Google Maps (Places API, chiave GOOGLE_MAPS_API_KEY).

Uso:
  zona.py "personal trainer Varese" [--max 60]
Stampa nome, voto, numero recensioni, sito, indirizzo. Fino a 60 risultati (3 pagine).
Costo: circa 0,03 $ a pagina da 20 risultati. Non lanciarlo a raffica.
"""
import argparse, json, os, time, urllib.request


def chiave():
    k = os.environ.get("GOOGLE_MAPS_API_KEY")
    if not k:
        raise SystemExit("GOOGLE_MAPS_API_KEY mancante nell'ambiente")
    return k


p = argparse.ArgumentParser()
p.add_argument("query")
p.add_argument("--max", type=int, default=60)
a = p.parse_args()
campi = ("places.displayName,places.rating,places.userRatingCount,"
         "places.websiteUri,places.formattedAddress,nextPageToken")
risultati, token = [], None
while len(risultati) < a.max:
    corpo = {"textQuery": a.query, "languageCode": "it", "pageSize": 20}
    if token:
        corpo["pageToken"] = token
    req = urllib.request.Request(
        "https://places.googleapis.com/v1/places:searchText",
        data=json.dumps(corpo).encode(), method="POST",
        headers={"Content-Type": "application/json", "X-Goog-Api-Key": chiave(),
                 "X-Goog-FieldMask": campi})
    d = json.load(urllib.request.urlopen(req, timeout=20))
    risultati += d.get("places", [])
    token = d.get("nextPageToken")
    if not token:
        break
    time.sleep(2)

risultati = risultati[:a.max]
print(f"{len(risultati)} risultati per «{a.query}»\n")
for r in sorted(risultati, key=lambda x: -(x.get("userRatingCount") or 0)):
    print(f"- {r['displayName']['text']} · {r.get('rating', '-')}★ "
          f"({r.get('userRatingCount', 0)} recensioni) · {r.get('websiteUri', 'senza sito')} · "
          f"{r.get('formattedAddress', '')}")
voti = sorted(r["userRatingCount"] for r in risultati if r.get("userRatingCount"))
if voti:
    print(f"\nRecensioni totali: {sum(voti)} · mediana per attività: {voti[len(voti) // 2]}")
