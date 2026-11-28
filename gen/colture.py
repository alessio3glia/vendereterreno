# Guide "vendere un <coltura> in <regione>", solo dove il CREA 2024 riporta almeno due quotazioni per quella coltura.
# Uso: python3 gen/colture.py
import hashlib, re
from comune import scrivi, fonti
from crea import Q, TAB
from regioni import NOMI, IN, euro

GRUPPI = [
    ('vigneto', 'un vigneto', 'vigneti', r'vign|barbera|moscato|vitivinic', '/guide/vendere-un-vigneto'),
    ('oliveto', 'un oliveto', 'oliveti', r'olivet', '/guide/vendere-un-oliveto'),
    ('seminativo', 'un seminativo', 'seminativi', r'seminativ|arativ', '/guide/quanto-vale-un-terreno-agricolo'),
    ('frutteto', 'un frutteto', 'frutteti', r'frutt|noccio|agrum', '/guide/quanto-vale-un-terreno-agricolo'),
    ('terreno-orticolo', 'un terreno orticolo', 'terreni orticoli', r'ortic|ortive|orti\b|ortofl|ortagg|vivai|serra|floric', '/guide/quanto-vale-un-terreno-agricolo'),
    ('prato-o-pascolo', 'un prato o un pascolo', 'prati e pascoli', r'prat|pascol|foragg', '/guide/quanto-vale-un-terreno-agricolo'),
    ('risaia', 'una risaia', 'risaie', r'risai', '/guide/quanto-vale-un-terreno-agricolo'),
    ('bosco', 'un bosco', 'boschi', r'bosc|sughere', '/guide/vendere-un-bosco'),
]

def pagina(rs, g, righe):
    slug, un, plur, _, guida = g
    n, i = NOMI[rs], IN[rs]
    sale = [0]
    def v(*x):
        sale[0] += 1
        return x[int(hashlib.md5(f'{rs}{slug}{sale[0]}'.encode()).hexdigest(), 16) % len(x)]
    media = TAB[rs][5]
    def num(x):
        m = re.findall(r'\d{1,3}(?:\.\d{3})+|\d+(?:,\d+)?(?= milion)', x)
        if not m: return None
        k = m[0]
        return float(k.replace(',', '.')) * 1_000_000 if '.' not in k else float(k.replace('.', ''))
    vals = [(num(r[2]), r) for r in righe if num(r[2])]
    estremi = ''
    if len(vals) >= 2:
        hi = max(vals, key=lambda x: x[0]); lo = min(vals, key=lambda x: x[0])
        estremi = (f'Le quotazioni più alte riguardano {hi[1][0]} ({hi[1][1]}, {hi[1][2]} €/ha), le più basse {lo[1][0]} ({lo[1][1]}, {lo[1][2]} €/ha)'
                   + ': anche dentro la stessa regione la zona conta quanto la coltura.')
    corpo = [f'# Vendere {un} {i}',
             f'**Il CREA ha raccolto per il 2024 {len(righe)} quotazioni di {plur} {i}: le trovi qui sotto, zona per zona. Come riferimento, la media regionale di tutti i terreni agricoli è {euro(media)} per ettaro.**',
             v(f'## Quanto valgono i {plur} {i}', f'## Le quotazioni dei {plur}', f'## Prezzi per ettaro: {plur} {i}', f'## {plur.capitalize()}: i valori del 2024', f'## Zona per zona'),
             '| Zona | Terreno | Valore (€/ha) |\n|---|---|---|\n' + '\n'.join(f'| {z} | {c} | {val} |' for z, c, val in righe),
             estremi,
             v('Fonte: CREA, Indagine sul mercato fondiario, Rapporto 2024. Sono quotazioni riferite da operatori del mercato locale, non prezzi garantiti.', 'Valori del CREA per il 2024, raccolti da testimoni del mercato: servono a orientarsi, il prezzo dipende dal singolo terreno.', 'Dati CREA 2024 da indagine presso operatori locali: un riferimento, non un listino.', 'I numeri vengono dall’indagine 2024 del CREA sul mercato fondiario.', 'Quotazioni indicative: il CREA le raccoglie ogni anno da tecnici, agenti e agricoltori della zona.'),
             v('## Prima di vendere', '## I passaggi', '## Cosa preparare', '## Dalla stima al rogito', '## Come procedere'),
             v(f'Verifica se c’è un affittuario o un confinante coltivatore con diritto di [prelazione](/guide/prelazione-agraria), chiedi al Comune il [certificato di destinazione urbanistica](/guide/certificato-di-destinazione-urbanistica) e prepara i [documenti](/guide/documenti-per-vendere-un-terreno).', f'Prima del rogito: chi coltiva il terreno o quelli accanto può avere la [prelazione](/guide/prelazione-agraria); il Comune rilascia il [certificato urbanistico](/guide/certificato-di-destinazione-urbanistica).', f'Il percorso è quello descritto in [come vendere un terreno agricolo](/guide/come-vendere-un-terreno-agricolo), con attenzione alla [notifica della prelazione](/guide/notifica-della-prelazione-agraria).',
               f'Gli stessi passaggi di ogni terreno: [prelazione agraria](/guide/prelazione-agraria), [certificato urbanistico](/guide/certificato-di-destinazione-urbanistica) e [tasse](/guide/tasse-vendita-terreno-agricolo).',
               f'Documenti in ordine, notifica della [prelazione](/guide/notifica-della-prelazione-agraria) e rogito: [come vendere un terreno agricolo](/guide/come-vendere-un-terreno-agricolo).'),
             f'Tutti i valori di {n} sono nella [pagina regionale](/regioni/{rs}). Per una stima del tuo terreno usa il modulo qui sotto: la prima valutazione è gratuita.']
    meta = dict(titolo=f'Vendere {un} {i}: prezzi per ettaro 2024 zona per zona', descrizione=f'Quanto valgono i {plur} {i}: {len(righe)} quotazioni per zona rilevate dal CREA nel 2024, cosa fa salire il prezzo e i passaggi per vendere.',
                tema='tipi', breve=f'{plur.capitalize()} {i}', dati={'Regione': n, 'Terreno': plur, 'Quotazioni CREA 2024': str(len(righe)), 'Media regionale (tutti i terreni)': f'{euro(media)}/ha'},
                faq=[{'d': f'Quanto valgono i {plur} {i}?', 'r': f'Dipende dalla zona: il CREA riporta per il 2024, per esempio, {righe[0][1]} in {righe[0][0]} a {righe[0][2]} euro per ettaro.'}],
                fonti=fonti('crea', 'crea_pag'))
    scrivi('guide', f'vendere-{slug}-{rs}', meta, '\n\n'.join(corpo))
    return 1

if __name__ == '__main__':
    n = 0
    for rs, righe in Q.items():
        for g in GRUPPI:
            sel = [r for r in righe if re.search(g[3], r[1], re.I)]
            if len(sel) >= 3:
                n += pagina(rs, g, sel)
    print(n, 'guide regione × coltura')
