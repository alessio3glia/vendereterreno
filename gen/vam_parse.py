# Legge i PDF dei valori agricoli medi dell'Agenzia delle Entrate (uno per provincia) e scrive gen/dati/vam.json.
# Uso: python3 gen/vam_parse.py <cartella pdf> <scelti.txt>
import json, re, subprocess, sys, os

def pagine(pdf):
    t = subprocess.run(['pdftotext', '-layout', pdf, '-'], capture_output=True, text=True).stdout
    return t.split('\f')

def parse(pdf):
    out, prov, anno = [], None, None
    for pg in pagine(pdf):
        L = pg.split('\n')
        for l in L:
            m = re.search(r'Ufficio (?:provinciale|del territorio) di (.+?)(?:\s{2,}|$)', l)
            if m and not prov: prov = m.group(1).strip()
            m = re.search(r'Annualit. (\d{4})', l)
            if m and not anno: anno = int(m.group(1))
        idx = [i for i, l in enumerate(L) if 'REGIONE AGRARIA N' in l and '°' in l]
        if not idx: continue
        i0 = idx[0]
        hdr = L[i0]
        pos = [m.start() for m in re.finditer(r'REGIONE AGRARIA N°', hdr)]
        nums = re.findall(r'N°:\s*(\d+)', hdr)
        cut = pos[1] if len(pos) > 1 else 10**6
        blocchi = [dict(n=int(nums[k]), nome='', comuni='', valori={}) for k in range(len(nums))]
        ic = next((i for i in range(i0, len(L)) if re.match(r'COLTUR[AE]\b', L[i].strip())), None)
        if ic is None: continue
        # nome e comuni
        testo = [[], []]
        for l in L[i0 + 1:ic]:
            testo[0].append(l[:cut]); testo[1].append(l[cut:])
        for k, b in enumerate(blocchi):
            righe = [x.strip() for x in testo[k] if x.strip()]
            if righe and not righe[0].startswith('Comuni di'): b['nome'] = righe[0]
            com = ' '.join(r for r in righe if not r == b['nome'])
            b['comuni'] = com.replace('Comuni di:', '').strip()
        vpos = [m.start() for m in re.finditer(r'Valore', L[ic])]
        mid = (vpos[0] + vpos[1]) / 2 if len(vpos) > 1 else 10**6
        ultimo = None
        for l in L[ic + 1:]:
            if 'Pagina' in l or not l.strip() or 'Agricolo' in l or '(Euro/Ha)' in l: continue
            m = re.match(r'^(\S.*?)(\s{2,}(.*))?$', l)
            if not m: continue
            resto = m.group(3) or ''
            if not re.search(r'\d', resto):
                # riga di continuazione del nome della coltura
                if ultimo and re.match(r'^[A-Z0-9`\' .,:()/-]+$', m.group(1).strip()):
                    vecchio, nuovo = ultimo, ultimo + ' ' + m.group(1).strip()
                    for b in blocchi:
                        if vecchio in b['valori']: b['valori'][nuovo] = b['valori'].pop(vecchio)
                    ultimo = nuovo
                continue
            col = m.group(1).strip()
            ultimo = col
            inizio = l.index(m.group(1)) + len(m.group(1))
            for nm in re.finditer(r'(?<![\w.,])(\d{2,7})(?:,\d{2})?(?![\w.-])', l):
                if nm.start() < inizio: continue
                k = 0 if nm.start() < mid else 1
                if k < len(blocchi): blocchi[k]['valori'].setdefault(col, int(nm.group(1)))
        out += blocchi
    return prov, anno, out

if __name__ == '__main__':
    cart, scelti = sys.argv[1], sys.argv[2]
    R = {}
    for riga in open(scelti):
        s, y, _ = riga.split()
        f = os.path.join(cart, f'{s}_{y}.pdf')
        if not os.path.exists(f) or open(f, 'rb').read(4) != b'%PDF': continue
        prov, anno, ra = parse(f)
        uniti = {}
        for r in ra:
            u = uniti.setdefault(r['n'], dict(n=r['n'], nome=r['nome'], comuni=r['comuni'], valori={}))
            if not u['comuni'] and r['comuni']: u['comuni'] = r['comuni']
            if (not u['nome'] or u['nome'] == '-') and r['nome']: u['nome'] = r['nome']
            for k, x in r['valori'].items(): u['valori'].setdefault(k, x)
        ra = [r for r in sorted(uniti.values(), key=lambda r: r['n']) if r['valori']]
        if ra: R[s] = dict(provincia=prov, anno=anno, regioni_agrarie=ra)
    json.dump(R, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'dati', 'vam.json'), 'w'), ensure_ascii=False, indent=1)
    print(len(R), 'province', sum(len(v['regioni_agrarie']) for v in R.values()), 'regioni agrarie')
