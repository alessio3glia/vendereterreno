# Pagine provincia (/valori-agricoli-medi/<provincia>) e regione agraria (/valori-agricoli-medi/<provincia>/<ra>)
# con i valori agricoli medi pubblicati dall'Agenzia delle Entrate (gen/dati/vam.json, da gen/vam_parse.py).
# Uso: python3 gen/vam.py
import json, os, re, hashlib, statistics
from comune import scrivi, fonti
from crea import TAB
from regioni import NOMI, IN, euro

QUI = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(os.path.join(QUI, 'dati', 'vam.json')))

REG = {'AL': 'piemonte', 'AT': 'piemonte', 'BI': 'piemonte', 'CN': 'piemonte', 'NO': 'piemonte', 'TO': 'piemonte', 'VB': 'piemonte', 'VC': 'piemonte', 'AO': 'valle-d-aosta',
       'BG': 'lombardia', 'BS': 'lombardia', 'CO': 'lombardia', 'CR': 'lombardia', 'LC': 'lombardia', 'LO': 'lombardia', 'MN': 'lombardia', 'MI': 'lombardia', 'MB': 'lombardia', 'PV': 'lombardia', 'SO': 'lombardia', 'VA': 'lombardia',
       'BZ': 'trentino-alto-adige', 'TN': 'trentino-alto-adige', 'BL': 'veneto', 'PD': 'veneto', 'RO': 'veneto', 'TV': 'veneto', 'VE': 'veneto', 'VI': 'veneto', 'VR': 'veneto',
       'GO': 'friuli-venezia-giulia', 'PN': 'friuli-venezia-giulia', 'TS': 'friuli-venezia-giulia', 'UD': 'friuli-venezia-giulia', 'GE': 'liguria', 'IM': 'liguria', 'SP': 'liguria', 'SV': 'liguria',
       'BO': 'emilia-romagna', 'FC': 'emilia-romagna', 'FE': 'emilia-romagna', 'MO': 'emilia-romagna', 'PC': 'emilia-romagna', 'PR': 'emilia-romagna', 'RA': 'emilia-romagna', 'RE': 'emilia-romagna', 'RN': 'emilia-romagna',
       'AR': 'toscana', 'FI': 'toscana', 'GR': 'toscana', 'LI': 'toscana', 'LU': 'toscana', 'MS': 'toscana', 'PI': 'toscana', 'PO': 'toscana', 'PT': 'toscana', 'SI': 'toscana',
       'PG': 'umbria', 'TR': 'umbria', 'AN': 'marche', 'AP': 'marche', 'FM': 'marche', 'MC': 'marche', 'PU': 'marche', 'FR': 'lazio', 'LT': 'lazio', 'RI': 'lazio', 'RM': 'lazio', 'VT': 'lazio',
       'AQ': 'abruzzo', 'CH': 'abruzzo', 'PE': 'abruzzo', 'TE': 'abruzzo', 'CB': 'molise', 'IS': 'molise', 'AV': 'campania', 'BN': 'campania', 'CE': 'campania', 'NA': 'campania', 'SA': 'campania',
       'BA': 'puglia', 'BT': 'puglia', 'BR': 'puglia', 'FG': 'puglia', 'LE': 'puglia', 'TA': 'puglia', 'MT': 'basilicata', 'PZ': 'basilicata',
       'CS': 'calabria', 'CZ': 'calabria', 'KR': 'calabria', 'RC': 'calabria', 'VV': 'calabria', 'AG': 'sicilia', 'CL': 'sicilia', 'CT': 'sicilia', 'EN': 'sicilia', 'ME': 'sicilia', 'PA': 'sicilia', 'RG': 'sicilia', 'SR': 'sicilia', 'TP': 'sicilia',
       'CA': 'sardegna', 'NU': 'sardegna', 'OR': 'sardegna', 'SS': 'sardegna', 'SU': 'sardegna'}

NOMIP = {'BZ': 'Bolzano', 'FC': 'Forlì-Cesena', 'MS': 'Massa-Carrara', 'PU': 'Pesaro e Urbino', 'VB': 'Verbano-Cusio-Ossola', 'AQ': 'L’Aquila', 'SP': 'La Spezia'}

def nomep(sigla, p):
    return NOMIP.get(sigla) or bello(p['provincia'])

def slug(s):
    s = s.lower().replace('’', ' ').replace('`', ' ').replace("'", ' ')
    for a, b in (('à', 'a'), ('è', 'e'), ('é', 'e'), ('ì', 'i'), ('ò', 'o'), ('ù', 'u')):
        s = s.replace(a, b)
    return re.sub(r'[^a-z0-9]+', '-', s).strip('-')

def bello(s):
    s = s.replace('`', '’').strip()
    piccole = {'di', 'del', 'della', 'delle', 'dei', 'degli', 'e', 'in', 'a', 'al', 'alla', 'da', 'sul', 'sulla', 'nel', 'nella', 'con', 'per'}
    parole = s.lower().split()
    return ' '.join(w if (i and w in piccole) else w[:1].upper() + w[1:] for i, w in enumerate(parole)).replace('D’', 'd’').replace('’a', '’A').replace(' S ', ' S. ')

def comuni(txt):
    v = [bello(c) for c in re.split(r',\s*', txt) if c.strip() and c.strip() not in ('-',)]
    return [c for c in v if len(c) > 1]

def DI(n):
    return {'L’Aquila': 'dell’Aquila', 'La Spezia': 'della Spezia'}.get(n, 'di ' + n)

def eur(v):
    return f'{v:,}'.replace(',', '.') + ' €'

def chiave(c):
    c = c.upper()
    for k, rx in (('Seminativo', r'^SEMINATIVO$'), ('Seminativo irriguo', r'^SEMINATIVO IRRIGUO$'), ('Vigneto', r'^VIGNETO'), ('Uliveto', r'^(ULIVETO|OLIVETO)'),
                  ('Frutteto', r'^FRUTTETO'), ('Orto', r'^ORTO'), ('Prato', r'^PRATO'), ('Pascolo', r'^PASCOLO'), ('Bosco', r'^BOSCO')):
        if re.search(rx, c): return k
    return None

def sintesi(valori):
    out = {}
    for c, v in valori.items():
        k = chiave(c)
        if k and k not in out: out[k] = v
    return out

def nome_ra(r):
    n = r['nome'].strip(' -')
    n = re.sub(r'^(N\.?\s*\d+|REGIONE AGRARIA N\.?\s*\d+)\s*[-–]?\s*', '', n, flags=re.I).strip()
    return bello(n) if n and n != '-' else ''

def ra_slug(r):
    nm = nome_ra(r)
    return f'regione-agraria-{r["n"]}' + (f'-{slug(nm)}' if nm else '')

def foglia(sigla, p, ps, r, mediana_sem):
    prov = nomep(sigla, p)
    rs = REG.get(sigla)
    nm = nome_ra(r)
    com = comuni(r['comuni'])
    vals = sorted(r['valori'].items(), key=lambda x: -x[1])
    sale = [0]
    def v(*x):
        sale[0] += 1
        return x[int(hashlib.md5(f'{sigla}{r["n"]}{sale[0]}'.encode()).hexdigest(), 16) % len(x)]
    sem = sintesi(r['valori']).get('Seminativo')
    titolo_ra = f'regione agraria n. {r["n"]}' + (f' ({nm})' if nm else '')
    corpo = [f'# Valori agricoli medi {p["anno"]}: {titolo_ra}, provincia {DI(prov)}',
             f'**La {titolo_ra} della provincia {DI(prov)} comprende {len(com)} comun{"e" if len(com) == 1 else "i"}' + (f': {", ".join(com[:6])}{" e altri" if len(com) > 6 else ""}' if com else '') + f'. Per l’annualità {p["anno"]} la commissione provinciale ha fissato valori per {len(vals)} tipi di coltura'
             + (f', dai {eur(vals[-1][1])} per ettaro di {vals[-1][0].lower().replace("`", "’")} ai {eur(vals[0][1])} di {vals[0][0].lower().replace("`", "’")}.**' if len(vals) > 1 else '.**'),
             v('## I valori per coltura', '## Valore agricolo medio per ettaro', f'## Le colture della {titolo_ra}'),
             '| Coltura | Valore agricolo medio (€/ha) |\n|---|---|\n' + '\n'.join(f'| {c.capitalize().replace("`", "’")} | {eur(x)} |' for c, x in vals),
             (f'Fonte: {p["fonte"]}, valori agricoli medi {p["anno"]}.' if p.get('fonte') else f'Fonte: Agenzia delle Entrate, Ufficio provinciale di {prov}, valori agricoli medi annualità {p["anno"]}.')]
    if com:
        corpo += [v('## I comuni', f'## Comuni della {titolo_ra}', '## Dove vale questa tabella'), ', '.join(com) + '.']
    if sem and mediana_sem:
        diff = round((sem / mediana_sem - 1) * 100)
        corpo += [v('## Rispetto al resto della provincia', '## Il confronto in provincia', f'## {prov}: il confronto'),
                  f'Per il seminativo il valore qui è {eur(sem)} per ettaro: ' + (f'circa il {abs(diff)}% {"in più" if diff > 0 else "in meno"} della mediana delle regioni agrarie della provincia ({eur(mediana_sem)}).' if abs(diff) >= 3 else f'in linea con la mediana delle regioni agrarie della provincia ({eur(mediana_sem)}).')]
    corpo += [v('## Valore agricolo medio e prezzo di mercato', '## Cosa significano questi numeri', '## Un riferimento, non il prezzo'),
              v('I valori agricoli medi sono valori amministrativi fissati ogni anno per regione agraria e coltura: utili come riferimento, ma il prezzo di vendita dipende dal mercato, dall’irrigazione, dall’accesso e dagli impianti.',
                'Il valore agricolo medio non è il prezzo a cui si vende: è un riferimento ufficiale. Per il mercato guarda anche le quotazioni del CREA nella pagina della regione.',
                'Chi compra e chi vende partono spesso da qui, ma il prezzo lo fa il mercato: coltura, acqua, accesso e confinanti contano più della media.')
              + (f' Le quotazioni di mercato {IN[rs]} sono nella [pagina regionale](/regioni/{rs}).' if rs else ''),
              v(f'## Vendi un terreno nella {titolo_ra}?', '## Una stima per il tuo terreno', '## Quanto vale il tuo?'),
              v('Indicaci comune, ettari e coltura: la prima valutazione è gratuita.', 'Con il modulo qui sotto chiedi una valutazione gratuita e riservata.', f'Scrivici dal modulo: ti diamo una stima con i valori della provincia e del mercato.')]
    dati = {'Provincia': prov, 'Regione agraria': f'n. {r["n"]}' + (f', {nm}' if nm else ''), 'Annualità': str(p['anno']), 'Comuni': str(len(com))}
    if sem: dati['Seminativo'] = f'{eur(sem)}/ha'
    faq = [{'d': f'Quanto vale un ettaro di seminativo nella {titolo_ra} {DI(prov)}?', 'r': f'Il valore agricolo medio {p["anno"]} è {eur(sem)} per ettaro.' if sem else 'La tabella dell’Agenzia delle Entrate non indica un valore per il seminativo in questa regione agraria.'}]
    if com:
        faq.append({'d': f'Quali comuni fanno parte della {titolo_ra} {DI(prov)}?', 'r': ', '.join(com) + '.'})
    meta = dict(titolo=f'Valori agricoli medi {prov}, {titolo_ra}: prezzi per ettaro {p["anno"]}', descrizione=f'Valori agricoli medi {p["anno"]} della {titolo_ra} in provincia {DI(prov)}' + (f' ({", ".join(com[:3])}{"…" if len(com) > 3 else ""})' if com else '') + f': {len(vals)} colture, in euro per ettaro.',
                madre=ps, luogo=prov, breve=f'in provincia {DI(prov)}', tema='', dati=dati, faq=faq, fonti=([{'nome': f'{p["fonte"]}, VAM {p["anno"]} provincia {DI(prov)}', 'url': p['url']}] if p.get('url') else []) + fonti('ade_vam', 'crea'))
    scrivi('foglie', f'{ps}--{ra_slug(r)}', meta, '\n\n'.join(corpo))

def provincia(sigla, p):
    prov = nomep(sigla, p)
    ps = slug(prov)
    rs = REG.get(sigla)
    ras = p['regioni_agrarie']
    sems = [sintesi(r['valori']).get('Seminativo') for r in ras]
    sems_ok = [x for x in sems if x]
    med = int(statistics.median(sems_ok)) if sems_ok else None
    for r in ras:
        foglia(sigla, p, ps, r, med)
    righe = []
    for r in ras:
        s = sintesi(r['valori'])
        nm = nome_ra(r)
        righe.append(f'| [n. {r["n"]}{" – " + nm if nm else ""}](/valori-agricoli-medi/{ps}/{ra_slug(r)}) | ' + ' | '.join(eur(s[k]) if k in s else '–' for k in ('Seminativo', 'Vigneto', 'Uliveto', 'Prato', 'Bosco')) + ' |')
    corpo = [f'# Valori agricoli medi in provincia {DI(prov)} ({p["anno"]})',
             f'**{"La " + p["fonte"] if p.get("fonte") else "L’Agenzia delle Entrate"} pubblica per la provincia {DI(prov)} i valori agricoli medi dell’annualità {p["anno"]}, divisi in {len(ras)} regioni agrarie.' + (f' Il seminativo va da {eur(min(sems_ok))} a {eur(max(sems_ok))} per ettaro, con una mediana di {eur(med)}.**' if len(sems_ok) > 1 else '**'),
             '## Regione agraria per regione agraria', 'Valori in euro per ettaro; il dettaglio di tutte le colture e dei comuni è nella pagina di ogni regione agraria.',
             '| Regione agraria | Seminativo | Vigneto | Uliveto | Prato | Bosco |\n|---|---|---|---|---|---|\n' + '\n'.join(righe)]
    if rs:
        corpo += [f'## Il mercato {IN[rs]}', f'Secondo il CREA, nel 2024 un ettaro {IN[rs]} valeva in media {euro(TAB[rs][5])}. Le quotazioni per coltura sono nella [pagina regionale](/regioni/{rs}).']
    corpo += ['## Valori agricoli medi e prezzo di vendita', 'Sono valori amministrativi, utili come riferimento: per vendere conta il mercato. Vedi [quanto vale un terreno agricolo](/guide/quanto-vale-un-terreno-agricolo) e i [passaggi per vendere](/guide/come-vendere-un-terreno-agricolo).']
    meta = dict(titolo=f'Valori agricoli medi provincia {DI(prov)} {p["anno"]}: tabella per regione agraria', descrizione=f'Valori agricoli medi {p["anno"]} della provincia {DI(prov)}: {len(ras)} regioni agrarie, seminativo, vigneto, uliveto, prato e bosco in euro per ettaro, con i comuni di ciascuna.',
                luogo=prov, breve=f'in provincia {DI(prov)}', dati={'Provincia': prov, 'Annualità': str(p['anno']), 'Regioni agrarie': str(len(ras))} | ({'Seminativo, mediana': f'{eur(med)}/ha'} if med else {}),
                faq=[{'d': f'Dove trovo i valori agricoli medi della provincia {DI(prov)}?', 'r': f'Li pubblica l’Agenzia delle Entrate: qui trovi l’annualità {p["anno"]}, regione agraria per regione agraria.'}],
                fonti=([{'nome': f'{p["fonte"]}, VAM {p["anno"]} provincia {DI(prov)}', 'url': p['url']}] if p.get('url') else []) + fonti('ade_vam', 'crea'))
    scrivi('luoghi', ps, meta, '\n\n'.join(corpo))
    return len(ras)

if __name__ == '__main__':
    n = sum(provincia(s, p) for s, p in sorted(D.items()))
    print(len(D), 'province,', n, 'regioni agrarie')
