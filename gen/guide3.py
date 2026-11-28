# Terza serie di guide di vendereterreno.com. Uso: python3 gen/guide3.py
from comune import scrivi, fonti

G = []
def g(slug, titolo, descr, tema, breve, dati, faq, fnt, corpo):
    G.append(dict(slug=slug, titolo=titolo, descrizione=descr, tema=tema, breve=breve, dati=dati, faq=[{'d': d, 'r': r} for d, r in faq], fonti=fonti(*fnt), corpo=corpo))

g('rivalutazione-del-valore-del-terreno', 'Rivalutazione del valore di un terreno: imposta del 18% per non pagare la plusvalenza',
  'Chi possiede un terreno al 1° gennaio può rideterminarne il valore con una perizia giurata e un’imposta sostitutiva del 18% sul valore stimato, da versare entro il 30 novembre, anche in tre rate. Dalla legge di bilancio 2025 la possibilità è permanente. Conviene quando la plusvalenza sarebbe tassata.',
  'fisco', 'Rivalutazione del terreno',
  {'Imposta sostitutiva': '18% del valore di perizia', 'Possesso': 'al 1° gennaio dell’anno', 'Scadenza': 'perizia giurata e versamento entro il 30 novembre', 'Rate': 'fino a 3 annuali, interessi del 3% sulle successive', 'Norma': 'art. 1, comma 30, legge 207/2024 (regime permanente)'},
  [('Quando conviene rivalutare un terreno?', 'Quando venderlo genererebbe una plusvalenza tassata: terreni edificabili, sempre, e terreni agricoli comprati da cinque anni o meno. Se la plusvalenza non è tassata, la rivalutazione non serve.'),
   ('Chi fa la perizia?', 'Un professionista abilitato, come ingegnere, architetto, geometra, agronomo o perito agrario, che la giura davanti al cancelliere del tribunale, al giudice di pace o a un notaio.'),
   ('Si può tornare indietro dopo aver pagato?', 'No: la scelta è irrevocabile e l’imposta versata non si recupera, anche se poi il valore rivalutato non viene usato.')],
  ['l207', 'fisco7', 'tuir67'],
  '''
# Rivalutazione del valore di un terreno: imposta del 18% per non pagare la plusvalenza

**Quando vendi un terreno edificabile, o un terreno agricolo comprato da cinque anni o meno, paghi le imposte sulla plusvalenza: la differenza tra prezzo di vendita e costo d’acquisto. La rivalutazione permette di sostituire il costo d’acquisto con il valore stimato da una perizia giurata, pagando un’imposta sostitutiva del 18% su quel valore. Dalla legge di bilancio 2025 non è più una proroga di anno in anno ma una regola permanente.**

## Come funziona

| Passaggio | Cosa fare |
|---|---|
| Possesso | il terreno deve essere tuo al **1° gennaio** dell’anno |
| Perizia | un professionista abilitato stima il valore al 1° gennaio e giura la perizia **entro il 30 novembre** |
| Versamento | imposta del **18%** sul valore di perizia, entro il 30 novembre, anche in **tre rate** annuali con interessi del 3% |
| Dichiarazione | i dati vanno indicati nella dichiarazione dei redditi |

## Quando conviene

La rivalutazione ha senso solo se la plusvalenza sarebbe tassata e se l’imposta del 18% sul valore intero costa meno delle imposte sulla plusvalenza. Il confronto da fare con il commercialista: il 18% del valore di perizia, contro le imposte sulla plusvalenza con la tua aliquota IRPEF o con l’imposta sostitutiva del 26% chiesta al notaio.

## Attenzione

- La scelta è **irrevocabile**: l’imposta pagata non si rimborsa e le rate vanno pagate anche se poi non vendi.
- Il valore di perizia conta: se il prezzo dell’atto è più basso, la plusvalenza calcolata sul valore rivalutato non c’è, ma l’imposta pagata resta.

Quando la plusvalenza è tassata lo spiega la guida sulla [plusvalenza nella vendita di un terreno](/guide/plusvalenza-vendita-terreno).
''')

g('terreno-con-uso-civico', 'Terreno gravato da uso civico: si può vendere?',
  'I terreni di uso civico e i domini collettivi sono inalienabili, indivisibili, inusucapibili e con destinazione agro-silvo-pastorale perpetua (art. 3 legge 168/2017). Prima di vendere un terreno su cui grava un uso civico va verificata e, se possibile, risolta la situazione con la Regione.',
  'documenti', 'Uso civico',
  {'Regime': 'inalienabile, indivisibile, inusucapibile (art. 3 L. 168/2017)', 'Destinazione': 'agro-silvo-pastorale perpetua', 'Chi verifica': 'Regione, ufficio usi civici; Comune', 'Norma storica': 'legge 1766/1927'},
  [('Come scopro se un terreno ha un uso civico?', 'Il certificato di destinazione urbanistica del Comune spesso lo indica; la verifica completa si chiede all’ufficio usi civici della Regione, che conserva gli accertamenti demaniali.'),
   ('Posso vendere un terreno di uso civico?', 'Non finché resta tale: il regime è l’inalienabilità. Servono le procedure regionali previste dalla legge, che non sono sempre possibili.'),
   ('Il notaio se ne accorge?', 'Il notaio verifica i documenti, ma l’uso civico non sempre risulta dai registri immobiliari: per questo conviene chiedere il certificato prima del preliminare.')],
  ['l168', 'l1766', 'dpr380'],
  '''
# Terreno gravato da uso civico: si può vendere?

**In molte zone d’Italia, soprattutto in montagna e nel Centro-Sud, esistono terreni su cui una comunità ha diritti antichi: pascolare, raccogliere legna, seminare. Sono gli usi civici. La legge 168/2017 stabilisce che i beni di uso civico e i domini collettivi restano inalienabili, indivisibili, inusucapibili e destinati per sempre all’uso agro-silvo-pastorale.**

## Perché è un problema per chi vende

Un terreno può risultare intestato a un privato al catasto e nei registri, ed essere comunque gravato da uso civico. In quel caso la vendita è a rischio: il compratore non acquista un bene libero e l’atto può essere contestato.

## Come verificare

| Dove | Cosa chiedere |
|---|---|
| Comune | il certificato di destinazione urbanistica, che spesso indica gli usi civici |
| Regione, ufficio usi civici | gli accertamenti demaniali e le verifiche sul foglio e la particella |
| Notaio | la ricostruzione della provenienza almeno ventennale |

## Cosa si può fare

Le leggi regionali, nel quadro della legge 1766/1927 e della legge 168/2017, prevedono procedure come la **legittimazione** delle occupazioni o la **sclassificazione**, con autorizzazioni e costi. Non sempre sono possibili: chiedi all’ufficio regionale prima di trattare il prezzo.

## Il consiglio

Fai la verifica **prima del preliminare**. Un compratore informato tratterà, uno che lo scopre dopo può chiedere la risoluzione del contratto.
''')

g('esproprio-di-un-terreno-agricolo', 'Esproprio di un terreno agricolo: indennità, cessione volontaria e coltivatori',
  'Quando un ente pubblico espropria un terreno, il proprietario ha diritto a un’indennità secondo il Testo unico espropri (D.P.R. 327/2001). Per le aree non edificabili la Corte costituzionale (sentenza 181/2011) ha escluso il criterio dei valori agricoli medi: conta il valore di mercato. Si può anche accettare la cessione volontaria.',
  'tipi', 'Esproprio',
  {'Norma': 'D.P.R. 327/2001 (Testo unico espropri)', 'Aree non edificabili': 'valore di mercato, dopo Corte cost. 181/2011', 'Alternativa': 'cessione volontaria all’ente', 'Affittuario o coltivatore': 'può avere un’indennità aggiuntiva'},
  [('L’indennità di esproprio si calcola con i valori agricoli medi?', 'Non più come criterio principale: la Corte costituzionale, con la sentenza 181/2011, ha dichiarato illegittimo il calcolo basato sui VAM per le aree non edificabili, perché lontano dal valore reale.'),
   ('Conviene la cessione volontaria?', 'Spesso sì: evita il contenzioso e il testo unico la incentiva. Prima di firmare conviene una stima indipendente del valore di mercato.'),
   ('Posso oppormi alla stima?', 'Sì, nei termini e con le procedure del testo unico, fino all’opposizione davanti alla Corte d’appello.')],
  ['dpr327', 'cost181', 'crea'],
  '''
# Esproprio di un terreno agricolo: indennità, cessione volontaria e coltivatori

**Strade, ferrovie, condotte, opere idrauliche: quando un’opera pubblica passa su un terreno privato, l’ente può espropriarlo. Il proprietario ha diritto a un’indennità, regolata dal Testo unico sulle espropriazioni (D.P.R. 327/2001). Per i terreni agricoli la regola è cambiata nel 2011.**

## La sentenza 181/2011

Il testo unico calcolava l’indennità delle aree non edificabili sui **valori agricoli medi** (VAM) della coltura. Con la sentenza **181 del 2011** la Corte costituzionale ha dichiarato illegittimo quel criterio: l’indennità deve avvicinarsi al **valore di mercato** del terreno, tenendo conto delle sue caratteristiche reali. I VAM restano un riferimento, ma non il tetto. Quelli della tua provincia sono nella pagina dei [valori agricoli medi](/valori-agricoli-medi).

## Le fasi

| Fase | Cosa succede |
|---|---|
| Vincolo preordinato all’esproprio | il terreno è destinato all’opera nello strumento urbanistico |
| Dichiarazione di pubblica utilità | l’opera viene approvata |
| Offerta dell’indennità provvisoria | puoi accettarla o no |
| Cessione volontaria o decreto di esproprio | il terreno passa all’ente |

## Cessione volontaria

Accettando di cedere il terreno all’ente si evita il contenzioso e si chiudono i tempi. Prima di firmare fai fare una **stima indipendente** del valore di mercato: l’offerta dell’ente è il punto di partenza della trattativa.

## Affittuari e coltivatori

Chi coltiva il fondo come affittuario, mezzadro o coltivatore diretto può avere diritto a un’**indennità aggiuntiva** prevista dal testo unico: va considerata anche quando il proprietario cede.
''')

g('vendere-un-terreno-con-ipoteca', 'Vendere un terreno con ipoteca o pignoramento: cosa fa il notaio',
  'Un terreno con ipoteca si può vendere: di solito il debito si estingue con il prezzo al momento del rogito e l’ipoteca si cancella. Per i mutui bancari la cancellazione è gratuita e semplificata (art. 40-bis TUB). Con un pignoramento in corso la vendita non è opponibile al creditore.',
  'documenti', 'Terreno con ipoteca',
  {'Ipoteca': 'il terreno si può vendere; il debito si paga con il prezzo', 'Mutuo bancario estinto': 'cancellazione gratuita e semplificata (art. 40-bis TUB)', 'Pignoramento': 'la vendita non vale contro il creditore procedente', 'Dove si verifica': 'ispezione ipotecaria all’Agenzia delle Entrate'},
  [('Posso vendere un terreno con un’ipoteca sopra?', 'Sì. Il notaio verifica l’importo del debito residuo e, di regola, una parte del prezzo va direttamente alla banca per estinguerlo; poi l’ipoteca si cancella.'),
   ('Chi paga la cancellazione dell’ipoteca?', 'Per i mutui concessi da banche e intermediari la cancellazione dopo l’estinzione è gratuita e avviene con la procedura semplificata dell’art. 40-bis del TUB. Negli altri casi serve un atto di assenso del creditore.'),
   ('E se il terreno è pignorato?', 'La vendita di un bene pignorato non è opponibile al creditore che procede: prima va chiusa la procedura, pagando il debito o con un accordo.')],
  ['tub40bis', 'cc2648'],
  '''
# Vendere un terreno con ipoteca o pignoramento: cosa fa il notaio

**Un terreno può essere gravato da un’ipoteca, per un mutuo o un debito, oppure essere pignorato da un creditore. Non sempre questo impedisce di venderlo, ma cambia il modo in cui si incassa il prezzo e i tempi dell’atto.**

## Ipoteca: si vende, e si paga il debito con il prezzo

| Passaggio | Come funziona |
|---|---|
| Verifica | ispezione ipotecaria sul terreno e conteggio del debito residuo |
| Al rogito | una parte del prezzo va al creditore per estinguere il debito |
| Dopo | l’ipoteca si cancella |

Per i **mutui bancari** estinti la cancellazione è **gratuita** e avviene con la procedura semplificata dell’art. 40-bis del Testo unico bancario: la banca la comunica alla Conservatoria. Per gli altri creditori serve un atto di assenso alla cancellazione.

## Pignoramento: prima va chiusa la procedura

Se il terreno è **pignorato**, la vendita non vale contro il creditore che procede e contro quelli intervenuti. Le strade sono pagare il debito e chiedere la chiusura della procedura, oppure trovare un accordo con i creditori. Il compratore non firmerà finché il pignoramento resta trascritto.

## Cosa dire al compratore

Le ipoteche risultano dai registri: è meglio dichiararle subito, con il conteggio del debito, che lasciarle scoprire al notaio. Nel preliminare si scrive che il terreno sarà venduto **libero da ipoteche** e come verrà pagato il creditore.
''')

if __name__ == '__main__':
    for x in G:
        meta = {k: x[k] for k in ('titolo', 'descrizione', 'tema', 'breve', 'dati', 'faq', 'fonti')}
        meta['slug'] = x['slug']
        scrivi('guide', x['slug'], meta, x['corpo'])
    print(len(G), 'guide nuove')
