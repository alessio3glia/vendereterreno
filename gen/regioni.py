# Pagine regionali: /regioni/<regione>, con i valori CREA 2024 per zona altimetrica e le quotazioni per coltura.
# Uso: python3 gen/regioni.py
import hashlib
from comune import scrivi, fonti
from crea import TAB, Q, COLONNE, ITALIA

NOMI = {'piemonte': 'Piemonte', 'valle-d-aosta': 'Valle d’Aosta', 'lombardia': 'Lombardia', 'trentino-alto-adige': 'Trentino-Alto Adige', 'veneto': 'Veneto',
        'friuli-venezia-giulia': 'Friuli-Venezia Giulia', 'liguria': 'Liguria', 'emilia-romagna': 'Emilia-Romagna', 'toscana': 'Toscana', 'umbria': 'Umbria',
        'marche': 'Marche', 'lazio': 'Lazio', 'abruzzo': 'Abruzzo', 'molise': 'Molise', 'campania': 'Campania', 'puglia': 'Puglia', 'basilicata': 'Basilicata',
        'calabria': 'Calabria', 'sicilia': 'Sicilia', 'sardegna': 'Sardegna'}
IN = {'piemonte': 'in Piemonte', 'valle-d-aosta': 'in Valle d’Aosta', 'lombardia': 'in Lombardia', 'trentino-alto-adige': 'in Trentino-Alto Adige', 'veneto': 'in Veneto',
      'friuli-venezia-giulia': 'in Friuli-Venezia Giulia', 'liguria': 'in Liguria', 'emilia-romagna': 'in Emilia-Romagna', 'toscana': 'in Toscana', 'umbria': 'in Umbria',
      'marche': 'nelle Marche', 'lazio': 'nel Lazio', 'abruzzo': 'in Abruzzo', 'molise': 'in Molise', 'campania': 'in Campania', 'puglia': 'in Puglia',
      'basilicata': 'in Basilicata', 'calabria': 'in Calabria', 'sicilia': 'in Sicilia', 'sardegna': 'in Sardegna'}

def euro(k):  # migliaia di euro -> "23.100 €"
    return f'{round(k * 1000):,}'.replace(',', '.') + ' €'

def pagina(rs):
    n, i = NOMI[rs], IN[rs]
    t = TAB[rs]
    sale = [0]
    def v(*x):
        sale[0] += 1
        return x[int(hashlib.md5(f'{rs}{sale[0]}'.encode()).hexdigest(), 16) % len(x)]
    media, var = t[5], t[6]
    conf = 'sopra' if media > ITALIA[5] else 'sotto'
    zone = [(COLONNE[j], t[j]) for j in range(5) if t[j] is not None]
    alta = max(zone, key=lambda z: z[1])
    bassa = min(zone, key=lambda z: z[1])
    righe = Q.get(rs, [])
    tend = 'stabili' if abs(var) < 0.3 else ('in crescita del ' + str(var).replace('.', ',') + '%' if var > 0 else 'in calo dello ' + str(abs(var)).replace('.', ',') + '%')
    corpo = [f'# Vendere un terreno agricolo {i}',
             f'**Secondo il CREA, nel 2024 un ettaro di terreno agricolo {i} valeva in media {euro(media)}, {conf} la media italiana di {euro(ITALIA[5])}, con prezzi {tend} rispetto al 2023.'
             + (f' I valori più alti sono in {alta[0].lower()} ({euro(alta[1])}), i più bassi in {bassa[0].lower()} ({euro(bassa[1])}).**' if len(zone) > 1 else '**'),
             v('## Quanto vale un ettaro, zona per zona', f'## I valori medi {i}', '## Il valore medio per zona altimetrica'),
             '| Zona | Valore medio per ettaro |\n|---|---|\n' + '\n'.join(f'| {z} | {euro(x)} |' for z, x in zone) + f'\n| **Media regionale** | **{euro(media)}** |',
             v('Fonte: CREA, Indagine sul mercato fondiario, valori medi 2024 per ettaro di superficie agricola utilizzata.', 'Valori CREA 2024, riferiti all’ettaro di superficie agricola utilizzata.', 'Dati: CREA, Rapporto 2024 sul mercato fondiario.')]
    if righe:
        corpo += [v(f'## Le quotazioni per coltura {i}', '## Prezzi segnalati per tipo di terreno', f'## Cosa vale di più {i}'),
                  v('Le quotazioni riportate dal CREA per il 2024, raccolte da operatori e testimoni del mercato locale:', 'Ecco i valori per coltura e zona che il CREA ha rilevato nel 2024:', 'Il CREA ha raccolto per il 2024 queste quotazioni, in euro per ettaro:'),
                  '| Zona | Terreno | Valore (€/ha) |\n|---|---|---|\n' + '\n'.join(f'| {z} | {c} | {val} |' for z, c, val in righe)]
    else:
        corpo += ['## Le quotazioni per coltura', f'Per {n} il rapporto 2024 del CREA non riporta quotazioni per singola coltura: il riferimento resta la media per zona altimetrica qui sopra, insieme ai valori agricoli medi della provincia pubblicati dall’Agenzia delle Entrate.']
    import glob, os
    figlie = sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'content', 'guide', f'vendere-*-{rs}.md')))
    if figlie:
        import yaml
        voci = [(os.path.basename(f)[:-3], yaml.safe_load(open(f).read().split('---')[1])['breve']) for f in figlie]
        corpo += [f'## Per tipo di terreno {i}', '\n'.join(f'- [{b}](/guide/{sl})' for sl, b in voci)]
    try:
        from vam import D as VAMD, REG as VAMREG, nomep, slug as vslug
        prov = sorted((nomep(sg, pp), pp['anno']) for sg, pp in VAMD.items() if VAMREG.get(sg) == rs)
        if prov:
            corpo += [f'## Valori agricoli medi per provincia {i}', 'Le tabelle dell’Agenzia delle Entrate, regione agraria per regione agraria:\n\n' + '\n'.join(f'- [{n} ({a})](/valori-agricoli-medi/{vslug(n)})' for n, a in prov)]
    except Exception as e:
        print('vam', e)
    corpo += [v('## Prima di mettere in vendita', '## Cosa preparare', '## I passaggi della vendita'),
              v(f'Le regole sono nazionali anche {i}: certificato di destinazione urbanistica del Comune, [prelazione agraria](/guide/prelazione-agraria) di affittuario o confinante coltivatore, imposta di registro a carico di chi compra.',
                f'Le leggi sulla vendita valgono in tutta Italia, {n} compresa: servono il [certificato di destinazione urbanistica](/guide/certificato-di-destinazione-urbanistica) e la verifica della [prelazione agraria](/guide/prelazione-agraria).',
                f'Che il terreno sia {i} o altrove, i passaggi sono gli stessi: [documenti](/guide/documenti-per-vendere-un-terreno), [prelazione](/guide/prelazione-agraria), preliminare e rogito.'),
              v(f'## Vendi un terreno {i}?', '## Una valutazione sul tuo terreno', '## Quanto vale il tuo?'),
              v('Raccontaci dove si trova, quanti ettari sono e cosa ci si coltiva: la prima valutazione è gratuita.', 'Con il modulo qui sotto chiedi una valutazione gratuita, con i valori della tua zona.', 'Scrivici con il modulo: ti diamo una stima gratuita e riservata.')]
    dati = {'Regione': n, 'Valore medio 2024': f'{euro(media)} per ettaro', 'Variazione sul 2023': f'{str(var).replace(".", ",")}%', 'Media Italia': f'{euro(ITALIA[5])} per ettaro'}
    faq = [{'d': f'Quanto vale un ettaro di terreno agricolo {i}?', 'r': f'Secondo il CREA, in media {euro(media)} nel 2024, con differenze forti tra zone e colture.'}]
    if righe:
        top = righe[0]
        faq.append({'d': f'Quali terreni valgono di più {i}?', 'r': f'Dipende da coltura e zona: per esempio il CREA segnala {top[1]} in {top[0]} a {top[2]} euro per ettaro. Le altre quotazioni sono nella tabella della pagina.'})
    meta = dict(titolo=f'Vendere un terreno agricolo {i}: prezzi per ettaro 2024 e come fare', descrizione=f'Quanto vale un terreno agricolo {i}: media di {euro(media)} per ettaro nel 2024 secondo il CREA, valori per zona altimetrica e per coltura, e i passaggi per vendere.',
                luogo=n, breve=i, dati=dati, faq=faq, fonti=fonti('crea', 'crea_pag', 'ade_vam'))
    scrivi('regioni', rs, meta, '\n\n'.join(corpo))

if __name__ == '__main__':
    for rs in NOMI:
        pagina(rs)
    print(len(NOMI), 'regioni')
