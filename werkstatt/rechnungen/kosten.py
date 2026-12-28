#!/usr/bin/env python3
"""Cost by stage. Prices and links live in seite/einkauf.py, the shopping list of the build page. Writes the tables for the report (kosten.md) and the totals for the online model (kosten.json)."""
import json, re, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'seite'))
import einkauf as K
zehn = lambda v: int(v / 10 + .5) * 10
euro = lambda v: f'{v:.2f}'.replace('.', ',')
E = [('Etappe 1: Schrank, Lager, Licht', K.E1), ('Etappe 2: Farbwechsler und 24 Aufwickler', K.E2), ('Etappe 3: Trockner für 5 Rollen', K.E3)]
out, summen = [], [zehn(K.summe(e)) for _, e in E]
for (titel, shops), s in zip(E, summen):
    z = []
    for shop, versand, _, items in shops:
        z += [f'| {f"[{n}]({u})" if u else n} | {"" if gesehen else "ca. "}{euro(p)} | {shop} |' for n, u, p, gesehen, _ in items]
        if versand: z.append(f'| Versand | ca. {euro(versand)} | {shop} |')
    out.append(f'| {titel} | € | Shop |\n|---|---|---|\n' + '\n'.join(z) + f'\n| **Summe** | **ca. {s}** | |\n')
(HERE / 'kosten.md').write_text('\n'.join(out) + '\n', encoding='utf8')
json.dump({'e1': f'{summen[0]} €', 'e2': f'{summen[1]} €', 'e3': f'{summen[2]} €', 'sum': f'{sum(summen)} €'}, open(HERE.parent / 'modell' / 'tabs' / 'kosten.json', 'w', encoding='utf8'), ensure_ascii=False)
print(summen, sum(summen))
