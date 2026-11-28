# Legge le tabelle VAM "a matrice" (colture in riga, regioni agrarie in colonna), come quelle della Regione Lazio.
# Uso come modulo: parse(pdf) -> {n_regione_agraria: {coltura: euro}}
import re, subprocess

NUM = re.compile(r'(\d{1,3}(?:\.\d{3})+|\d{3,6})(?:,\d{2})?')

def parse(pdf):
    t = subprocess.run(['pdftotext', '-layout', pdf, '-'], capture_output=True, text=True).stdout
    out = {}
    for pg in t.split('\f'):
        L = pg.split('\n')
        cols = None
        for l in L:
            hs = [(m.start(), int(m.group(1))) for m in re.finditer(r'\bN\s*[°\.]?\s*(\d{1,2})\b', l, re.I)]
            if len(hs) >= 2:
                ult = hs[-1][0] + 4
                hs += [(m.start() - 3, int(m.group(1))) for m in re.finditer(r'(?<![\d.,°])\b(\d{1,2})\b(?![\d.,])', l) if m.start() > ult]
            if len(hs) >= 2 and ('AGRAR' in l.upper() or re.match(r'^\s*(TIPO|N°)', l.strip()) or l.strip().startswith('N°') or 'TIPO DI COLTURA' in l.upper()):
                cols = hs
                continue
            if not cols: continue
            m = re.match(r'^\s*(?:\d{1,2}\s+)?([A-Za-zÀ-ú][A-Za-zÀ-ú .\'’`/()-]{2,}?)\s{2,}(.*)$', l)
            if not m: continue
            nome = m.group(1).strip()
            if re.search(r'valori|medi|€', nome, re.I): continue
            off = l.index(m.group(2))
            for nm in NUM.finditer(l, off):
                centro = (nm.start() + nm.end()) / 2
                # colonna con l'intestazione più vicina (le cifre sono allineate a destra sotto l'intestazione)
                n = min(cols, key=lambda c: abs(c[0] + 6 - centro))[1]
                v = int(nm.group(1).replace('.', ''))
                if v >= 100: out.setdefault(n, {}).setdefault(nome, v)
    return out
