# Aggiorna gen/dati/vam.json con i VAM 2026 pubblicati dalla Regione Lazio (tabelle a matrice).
# Mantiene nomi e comuni delle regioni agrarie dalle tabelle dell'Agenzia delle Entrate, quando ci sono.
import json, os, sys
from vam_matrice import parse
QUI = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(QUI, 'dati', 'vam.json')
BASE = 'https://regione.lazio.it/sites/default/files/'
FILE = {'RM': ('2026-01/VAM-Roma-2026', 'ROMA'), 'VT': ('2026-03/VAM-Viterbo-2026', 'VITERBO'), 'FR': ('2026-03/VAM-frosinone-2026', 'FROSINONE'), 'LT': ('2026-03/VAM_2026_LT', 'LATINA'), 'RI': ('2025-02/VAM-RIETI-2024_validi_per_2025', 'RIETI')}
cart = sys.argv[1]
D = json.load(open(P))
for s, (f, nome) in FILE.items():
    nuovi = parse(os.path.join(cart, os.path.basename(f) + '.pdf'))
    vecchi = {r['n']: r for r in D.get(s, {}).get('regioni_agrarie', [])}
    ra = []
    for n in sorted(nuovi):
        v = vecchi.get(n, {})
        ra.append(dict(n=n, nome=v.get('nome', ''), comuni=v.get('comuni', ''), valori=nuovi[n]))
    D[s] = dict(provincia=nome, anno=2025 if s == 'RI' else 2026, regioni_agrarie=ra, fonte='Regione Lazio (Commissione provinciale espropri)', url=BASE + f + '.pdf')
    print(s, len(ra), sum(1 for r in ra if r['comuni']))
json.dump(D, open(P, 'w'), ensure_ascii=False, indent=1)
