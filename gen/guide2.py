# Seconda serie di guide di vendereterreno.com. Uso: python3 gen/guide2.py
from comune import scrivi, fonti

G = []
def g(slug, titolo, descr, tema, breve, dati, faq, fnt, corpo):
    G.append(dict(slug=slug, titolo=titolo, descrizione=descr, tema=tema, breve=breve, dati=dati, faq=[{'d': d, 'r': r} for d, r in faq], fonti=fonti(*fnt), corpo=corpo))

g('usucapione-terreno-agricolo', 'Usucapione di un terreno agricolo: 20 anni, 15 anni o 5 anni',
  'Un terreno si acquista per usucapione con il possesso continuato per 20 anni (art. 1158 c.c.). Per i fondi rustici della piccola proprietà rurale bastano 15 anni, o 5 dalla trascrizione di un titolo idoneo acquistato in buona fede (art. 1159-bis c.c.), con la procedura della legge 346/1976.',
  'documenti', 'Usucapione',
  {'Regola generale': '20 anni di possesso (art. 1158 c.c.)', 'Piccola proprietà rurale': '15 anni (art. 1159-bis c.c.)', 'Con titolo trascritto in buona fede': '5 anni dalla trascrizione', 'Procedura speciale': 'legge 346/1976'},
  [('Posso vendere un terreno che ho usucapito?', 'Sì, ma per venderlo serve un titolo: la sentenza o il provvedimento che accerta l’usucapione, trascritto. Senza, il compratore non ha una provenienza sicura.'),
   ('Basta coltivare un terreno per usucapirlo?', 'Serve un possesso pacifico, pubblico e continuato, come se si fosse proprietari; la sola tolleranza del proprietario non basta. La valutazione spetta al giudice.')],
  ['cc1158', 'cc1159bis', 'l346'],
  '''
# Usucapione di un terreno agricolo: 20 anni, 15 anni o 5 anni

**Chi possiede un terreno in modo continuato e pubblico per vent’anni ne diventa proprietario (art. 1158 del Codice civile). Per i fondi rustici della piccola proprietà rurale la legge accorcia i tempi: 15 anni, oppure 5 anni dalla trascrizione se si è acquistato in buona fede da chi non era proprietario con un titolo idoneo (art. 1159-bis).**

## I tempi

| Caso | Tempo di possesso |
|---|---|
| Regola generale per gli immobili | 20 anni |
| Fondi rustici con annessi fabbricati in Comuni montani, o in altri Comuni entro i limiti di reddito di legge | 15 anni |
| Stessi fondi, acquistati in buona fede con titolo idoneo trascritto | 5 anni dalla trascrizione |

## Cosa conta

- Il fondo deve essere **destinato all’attività agricola**: secondo la Cassazione non basta l’iscrizione al catasto terreni.
- Il possesso deve essere **pacifico, pubblico e continuato**.
- La procedura speciale della **legge 346/1976** riguarda l’usucapione della piccola proprietà rurale.

## Perché conta per chi vende

Molti terreni di famiglia hanno una provenienza incompleta: successioni mai fatte, frazionamenti di fatto, confini spostati. Prima di cercare il compratore conviene sistemare la provenienza, anche con l’usucapione, perché il notaio la verificherà. Vedi [documenti per vendere un terreno](/guide/documenti-per-vendere-un-terreno).
''')

g('servitu-di-passaggio-terreno', 'Servitù di passaggio e terreno intercluso: cosa sapere prima di vendere',
  'Un terreno senza accesso alla strada pubblica (intercluso) ha diritto a ottenere un passaggio sul fondo vicino, con un’indennità (art. 1051 c.c.). Prima di vendere conviene sapere se il terreno ha servitù a favore o a carico, perché incidono sul valore.',
  'documenti', 'Servitù di passaggio',
  {'Fondo intercluso': 'diritto al passaggio coattivo (art. 1051 c.c.)', 'Indennità': 'dovuta al proprietario del fondo attraversato', 'Nell’atto': 'servitù attive e passive vanno dichiarate'},
  [('Un terreno senza strada si può vendere?', 'Sì, ma vale meno e trova pochi compratori, spesso solo i confinanti. Se è intercluso, può ottenere un passaggio sul fondo vicino con un’indennità.'),
   ('Le servitù passano al compratore?', 'Sì: le servitù seguono il terreno. Vanno indicate nell’atto, sia quelle a favore sia quelle a carico.')],
  ['cc1051', 'cc1027'],
  '''
# Servitù di passaggio e terreno intercluso: cosa sapere prima di vendere

**Un terreno senza accesso alla strada vale molto meno: chi compra non sa come entrarci con i mezzi. Il Codice civile dà al proprietario di un fondo intercluso il diritto di ottenere un passaggio sul fondo vicino, pagando un’indennità (art. 1051). Ma è meglio che il problema sia risolto prima della vendita.**

## Le servitù da controllare

- **Passaggio** a favore del terreno: come ci si arriva, se è scritto in un atto o solo di fatto.
- **Passaggio a carico** del terreno: se altri lo attraversano.
- **Acquedotto, elettrodotti, condotte**: occupano parte del fondo.

Le servitù prediali (artt. 1027 e seguenti) seguono il terreno e passano al compratore: vanno dichiarate nell’atto.

## Come sistemarle prima di vendere

1. Ricostruisci gli **atti** in cui sono state costituite.
2. Se il passaggio è solo di fatto, valuta di **formalizzarlo** con il vicino.
3. Se il terreno è intercluso, chiedi il **passaggio coattivo** con l’assistenza di un legale.

Il confinante, che spesso è il compratore più interessato, può avere anche il diritto di [prelazione agraria](/guide/prelazione-agraria).
''')

g('titoli-pac-e-vendita-del-terreno', 'Titoli PAC e vendita del terreno: cosa succede ai contributi',
  'I titoli PAC sono diritti all’aiuto dell’agricoltore, non del terreno: con la vendita del fondo non passano da soli. Si possono trasferire al compratore, se è un agricoltore in attività, con atto scritto e domanda all’organismo pagatore (circolare AGEA commentata da EC News).',
  'documenti', 'Titoli PAC',
  {'Di chi sono': 'dell’agricoltore che li detiene', 'Chi può riceverli': 'un agricoltore in attività', 'Come': 'atto scritto registrato e domanda all’organismo pagatore'},
  [('Se vendo il terreno perdo i titoli PAC?', 'I titoli restano tuoi, ma per incassare i pagamenti servono superfici ammissibili da abbinare. Se vendi tutta la terra, puoi trasferire i titoli al compratore o ad altri agricoltori.'),
   ('I titoli PAC aumentano il prezzo del terreno?', 'Possono essere oggetto di un accordo a parte con il compratore agricoltore; il CREA segnala che spesso chi compra cerca terra da abbinare ai titoli PAC.')],
  ['ecnews_pac', 'crea'],
  '''
# Titoli PAC e vendita del terreno: cosa succede ai contributi

**I titoli PAC sono diritti all’aiuto che appartengono all’agricoltore, non al terreno. Quando vendi il fondo i titoli non passano automaticamente: puoi tenerli, abbinandoli ad altre superfici, oppure trasferirli al compratore se è un agricoltore in attività.**

## Come si trasferiscono

Secondo la circolare AGEA commentata da EC News:

- chi riceve i titoli deve essere un **agricoltore in attività**;
- serve un **atto scritto registrato** e la domanda all’**organismo pagatore**;
- il trasferimento va fatto entro il termine della domanda della campagna;
- chi cede non deve avere **debiti** aperti con l’organismo pagatore.

Le regole operative cambiano con le campagne: il CAA che segue il tuo fascicolo aziendale conferma i passaggi aggiornati.

## Perché conta nella vendita

Il CREA indica tra i motivi di acquisto di terra proprio l’**accorpamento con i titoli PAC**. Se vendi a un agricoltore, titoli e terreno possono far parte della stessa trattativa.
''')

g('fotovoltaico-su-terreno-agricolo', 'Fotovoltaico su terreno agricolo: divieti, eccezioni e offerte di acquisto',
  'Dal decreto Agricoltura (D.L. 63/2024, art. 5) i nuovi impianti fotovoltaici con moduli a terra nelle aree agricole sono vietati, con eccezioni come le comunità energetiche, i progetti PNRR e il rifacimento di impianti esistenti. Il CREA segnala comunque offerte alte per terreni vicini alla rete elettrica.',
  'tipi', 'Fotovoltaico',
  {'Regola': 'divieto di nuovi impianti con moduli a terra in aree agricole (D.L. 63/2024, art. 5)', 'Eccezioni': 'comunità energetiche, PNRR, rifacimento di impianti esistenti senza nuova superficie', 'Prezzi segnalati dal CREA': 'fino a 110.000 €/ha in Lombardia per l’agrivoltaico, legati alle autorizzazioni'},
  [('Posso vendere il mio terreno a chi vuole fare un impianto fotovoltaico?', 'Sì, ma verifica con un tecnico se sul terreno l’impianto è autorizzabile dopo il D.L. 63/2024: spesso gli accordi sono preliminari condizionati alle autorizzazioni.'),
   ('Diritto di superficie o vendita?', 'Il CREA segnala in Veneto canoni di 4.000–6.000 euro l’anno per ettaro per 20–30 anni in cambio di un diritto di superficie, formula che però sta perdendo attrattiva per ragioni fiscali.')],
  ['dl63', 'ance_fv', 'crea'],
  '''
# Fotovoltaico su terreno agricolo: divieti, eccezioni e offerte di acquisto

**Il decreto Agricoltura (D.L. 63/2024, art. 5) ha vietato i nuovi impianti fotovoltaici con moduli collocati a terra nelle aree agricole. Restano eccezioni, come le comunità energetiche rinnovabili, i progetti PNRR e il rifacimento di impianti esistenti senza aumentare la superficie occupata. Per chi vende, conta capire se l’offerta che riceve sta in piedi.**

## Cosa dice la regola, secondo ANCE

- **Divieto** di nuovi impianti con moduli a terra in area agricola.
- **Consentiti** gli interventi su impianti esistenti che non aumentano l’area occupata.
- **Esclusi** dal divieto i progetti per comunità energetiche rinnovabili e quelli del PNRR.
- Le procedure **già avviate** prima del decreto seguono le regole precedenti.

## Le offerte sul mercato

| Zona | Offerta segnalata dal CREA (2024) |
|---|---|
| Lombardia, impianti agrivoltaici | fino a 110.000 €/ha, legati alle autorizzazioni |
| Rodigino | canoni di 4.000–6.000 €/ha l’anno per 20–30 anni, per un diritto di superficie |
| Friuli-Venezia Giulia | circa 60.000 €/ha in alcuni casi |
| Sardegna, serre fotovoltaiche | quasi 40.000 €/ha |

## Come valutare un’offerta

1. Chiedi su quale **titolo autorizzativo** si basa il progetto.
2. Preferisci un **preliminare condizionato** alle autorizzazioni, con caparra.
3. Confronta **vendita** e **diritto di superficie** con il commercialista: cambiano tasse e rischi.
''')

g('vendere-un-rudere-o-casale', 'Vendere un rudere o un casale con terreno: catasto e conformità',
  'Se insieme al terreno vendi un fabbricato, l’atto deve contenere le menzioni urbanistiche (legge 47/1985, art. 40) e, per i fabbricati censiti al catasto urbano, la dichiarazione di conformità catastale (D.L. 78/2010, art. 19). Un rudere in cattivo stato va comunque accatastato correttamente.',
  'tipi', 'Rudere o casale',
  {'Menzioni urbanistiche': 'estremi dei titoli edilizi o dichiarazione di costruzione ante 1967 (L. 47/1985, art. 40)', 'Catasto': 'conformità di planimetria e dati (D.L. 78/2010, art. 19)', 'Terreno': 'certificato di destinazione urbanistica (D.P.R. 380/2001, art. 30)'},
  [('Un casale abbandonato si può vendere?', 'Sì, ma la situazione catastale e urbanistica deve essere chiara: spesso serve un tecnico per aggiornare il catasto prima del rogito.'),
   ('Il rudere fa salire il valore del terreno?', 'Può farlo, se è recuperabile secondo il piano regolatore: è una verifica da fare con un tecnico prima di fissare il prezzo.')],
  ['l47_40', 'dl78_19', 'dpr380'],
  '''
# Vendere un rudere o un casale con terreno: catasto e conformità

**Un terreno con un casale o un rudere si vende come un pacchetto, ma i due beni seguono regole diverse. Per il terreno serve il certificato di destinazione urbanistica; per il fabbricato le menzioni urbanistiche nell’atto (legge 47/1985, art. 40) e la conformità catastale (D.L. 78/2010, art. 19).**

## Il fabbricato

- **Titoli edilizi**: estremi del permesso o della licenza, oppure dichiarazione che la costruzione è iniziata prima del 1° settembre 1967.
- **Catasto**: dati e planimetria conformi allo stato di fatto; i fabbricati rurali vanno censiti correttamente.
- **Abusi**: un abuso non sanato può bloccare la vendita o abbassare molto il prezzo.

## Il terreno

- [Certificato di destinazione urbanistica](/guide/certificato-di-destinazione-urbanistica).
- [Prelazione agraria](/guide/prelazione-agraria) se ci sono affittuari o confinanti coltivatori.

## Prima di mettere in vendita

Fai verificare a un tecnico stato catastale e urbanistico del fabbricato e cosa permette il piano regolatore: recupero, ampliamento, cambio d’uso. È quello che il compratore pagherà.
''')

g('affittare-o-vendere-un-terreno-agricolo', 'Affittare o vendere un terreno agricolo: durata, canone e prelazione',
  'Un contratto d’affitto di fondo rustico dura per legge almeno 15 anni (legge 203/1982, art. 1), salvo accordi in deroga firmati con l’assistenza delle organizzazioni agricole (art. 45). Affittare blocca il terreno a lungo e dà all’affittuario la prelazione in caso di vendita.',
  'prelazione', 'Affittare o vendere',
  {'Durata minima per legge': '15 anni (L. 203/1982, art. 1)', 'Accordi in deroga': 'con l’assistenza delle organizzazioni professionali (art. 45)', 'Se poi vendi': 'prelazione dell’affittuario coltivatore'},
  [('Posso affittare per pochi anni?', 'Sì, con un accordo in deroga firmato con l’assistenza delle organizzazioni professionali agricole (art. 45 della legge 203/1982); senza, la durata è quella di legge.'),
   ('Un terreno affittato si vende peggio?', 'Per chi vuole coltivarlo subito sì; per l’affittuario stesso è spesso l’acquisto più interessante.')],
  ['l203_1', 'l590'],
  '''
# Affittare o vendere un terreno agricolo: durata, canone e prelazione

**Se non vuoi coltivare il terreno hai due strade: affittarlo o venderlo. L’affitto di un fondo rustico, per legge, dura almeno 15 anni (legge 203/1982), salvo accordi in deroga firmati con l’assistenza delle organizzazioni agricole. E se poi decidi di vendere, l’affittuario coltivatore avrà la prelazione.**

## Il confronto

| | Affitto | Vendita |
|---|---|---|
| Entrata | canone annuo | prezzo, una volta |
| Durata | almeno 15 anni, salvo deroga (art. 45) | definitiva |
| Se vendi dopo | prelazione dell’affittuario | — |
| Tasse | il canone è reddito | plusvalenza solo in alcuni casi |

## Quando conviene affittare

- Se pensi di **vendere più avanti** a un prezzo migliore.
- Se il terreno serve a un **agricoltore vicino** che però non può comprare ora.

## Quando conviene vendere

- Se il terreno **non rende** e costa in tasse e manutenzione.
- Se hai un **compratore** interessato, magari il confinante: [prelazione agraria](/guide/prelazione-agraria).
''')

g('preliminare-di-vendita-terreno', 'Preliminare di vendita di un terreno: caparra, condizioni e trascrizione',
  'Nel preliminare di vendita di un terreno agricolo si fissano prezzo, caparra e data del rogito, e si prevede la condizione della prelazione agraria. La caparra confirmatoria si trattiene o si restituisce doppia in caso di inadempimento (art. 1385 c.c.); il preliminare si può trascrivere (art. 2645-bis c.c.).',
  'prelazione', 'Preliminare',
  {'Caparra': 'confirmatoria (art. 1385 c.c.)', 'Trascrizione': 'possibile, con atto notarile (art. 2645-bis c.c.)', 'Condizioni tipiche': 'prelazione non esercitata, certificato urbanistico, mutuo'},
  [('Il preliminare serve per la prelazione agraria?', 'Sì: è il documento da notificare all’affittuario o al confinante, con il nome del compratore, il prezzo e le condizioni.'),
   ('Conviene trascrivere il preliminare?', 'Protegge il compratore da ipoteche o vendite ad altri nel frattempo; richiede l’atto pubblico o la scrittura autenticata.')],
  ['cc1385', 'cc2645bis', 'l590'],
  '''
# Preliminare di vendita di un terreno: caparra, condizioni e trascrizione

**Per un terreno agricolo il preliminare è più importante che per una casa: è il documento che si notifica a chi ha la prelazione agraria. Deve contenere il nome del compratore, il prezzo e tutte le condizioni, perché chi ha la prelazione può comprare solo a quelle stesse condizioni.**

## Cosa scrivere

- **Prezzo** e modalità di pagamento.
- **Caparra confirmatoria**: se una parte non adempie l’altra la trattiene o ne chiede il doppio (art. 1385 c.c.).
- **Clausola di prelazione**: il contratto è subordinato al mancato esercizio della prelazione.
- **Altre condizioni**: certificato di destinazione urbanistica conforme, frazionamento, mutuo del compratore.
- **Data** del rogito.

## La trascrizione

Il preliminare fatto con atto pubblico o scrittura autenticata si può trascrivere (art. 2645-bis c.c.): protegge il compratore da ipoteche e vendite ad altri fino al rogito.

## Dopo la firma

Si notifica a chi ha la prelazione con raccomandata: [come si fa](/guide/notifica-della-prelazione-agraria).
''')

if __name__ == '__main__':
    for x in G:
        meta = {k: x[k] for k in ('titolo', 'descrizione', 'tema', 'breve', 'dati', 'faq', 'fonti')}
        meta['slug'] = x['slug']
        scrivi('guide', x['slug'], meta, x['corpo'])
    print(len(G), 'guide nuove')
