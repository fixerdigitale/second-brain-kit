#!/usr/bin/env python3
"""Google Trends gratis (libreria trendspy). Valori relativi 0-100, non volumi.

Uso:
  trends.py confronto "parola 1" "parola 2" ... [--geo IT] [--periodo "today 12-m"]
  trends.py correlate "parola" [--geo IT]
  trends.py regioni "parola" [--geo IT]
Max 5 parole per confronto. Se Google risponde 429, aspetta qualche minuto e riprova una volta.
"""
import argparse

p = argparse.ArgumentParser()
p.add_argument("azione", choices=["confronto", "correlate", "regioni"])
p.add_argument("parole", nargs="+")
p.add_argument("--geo", default="IT")
p.add_argument("--periodo", default="today 12-m")
a = p.parse_args()
try:
    from trendspy import Trends
except ImportError as exc:
    raise SystemExit("dipendenza mancante: installa trendspy") from exc
t = Trends()

if a.azione == "confronto":
    df = t.interest_over_time(a.parole[:5], geo=a.geo, timeframe=a.periodo)
    df = df.drop(columns=["isPartial"], errors="ignore")
    print(f"Google Trends {a.geo}, {a.periodo} (0-100, relativo al picco del gruppo)\n")
    print("Media del periodo:")
    print(df.mean().round(1).sort_values(ascending=False).to_string())
    print("\nUltime 8 settimane:")
    print(df.tail(8).to_string())
    meta = len(df) // 2
    if meta:
        print("\nTendenza (seconda metà vs prima metà del periodo):")
        for c in df.columns:
            v1, v2 = df[c][:meta].mean(), df[c][meta:].mean()
            delta = (v2 - v1) / v1 * 100 if v1 else 0
            print(f"  {c}: {'+' if delta >= 0 else ''}{delta:.0f}%")
elif a.azione == "correlate":
    r = t.related_queries(a.parole[0], geo=a.geo, timeframe=a.periodo)
    for k in ("top", "rising"):
        if r.get(k) is not None:
            print(f"\n== {k} ==")
            print(r[k].head(25).to_string(index=False))
elif a.azione == "regioni":
    df = t.interest_by_region(a.parole[0], geo=a.geo, timeframe=a.periodo)
    print(df.sort_values(df.columns[0], ascending=False).head(20).to_string())
