# Guide di vendereterreno.com: una domanda per guida, norme citate con fonte.
# Uso: python3 gen/guide.py
from comune import scrivi, fonti

G = []
def g(slug, titolo, descr, tema, breve, dati, faq, fnt, corpo):
    G.append(dict(slug=slug, titolo=titolo, descrizione=descr, tema=tema, breve=breve, dati=dati, faq=[{'d': d, 'r': r} for d, r in faq], fonti=fonti(*fnt), corpo=corpo))

g('come-vendere-un-terreno-agricolo', 'Come vendere un terreno agricolo: i passaggi dalla valutazione al rogito',
  'Per vendere un terreno agricolo si parte dalla valutazione e dai documenti catastali e urbanistici, si verifica chi ha diritto di prelazione (affittuario o confinante coltivatore), si firma il preliminare, lo si notifica a chi ha la prelazione e poi si va dal notaio con il certificato di destinazione urbanistica.',
  'generale', 'Come vendere un terreno',
  {'Documento chiave': 'certificato di destinazione urbanistica (art. 30 D.P.R. 380/2001)', 'Prelazione': 'affittuario coltivatore o confinante coltivatore diretto', 'Termine per la prelazione': '30 giorni dalla notifica del preliminare', 'Imposta di chi compra': '15% di registro, agevolazioni per coltivatori diretti e IAP'},
  [('Serve un’agenzia per vendere un terreno agricolo?', 'Non è obbligatorio. Chi fa da intermediario a pagamento deve però essere iscritto come agente d’affari in mediazione (legge 39/1989).'),
   ('Posso vendere un terreno affittato?', 'Sì, ma l’affittuario coltivatore ha diritto di prelazione e il contratto d’affitto continua con chi compra fino alla scadenza.'),
   ('Quanto tempo ci vuole per vendere un terreno agricolo?', 'La parte formale richiede qualche settimana: il certificato di destinazione urbanistica, i 30 giorni per la prelazione e il rogito. Il tempo vero è quello per trovare il compratore.')],
  ['dpr380', 'l590', 'l817', 'l39', 'crea'],
  '''
# Come vendere un terreno agricolo: i passaggi dalla valutazione al rogito

**Vendere un terreno agricolo è diverso dal vendere una casa per tre motivi: il prezzo dipende dalla coltura e dalla zona, l’affittuario o il confinante coltivatore possono avere il diritto di comprare per primi, e l’atto deve avere allegato il certificato di destinazione urbanistica del Comune.**

## I passaggi, in ordine

1. **Valutazione**: quanto vale un ettaro nella tua zona e per la tua coltura. I valori medi regione per regione sono in [quanto vale un terreno agricolo](/guide/quanto-vale-un-terreno-agricolo).
2. **Documenti**: visura e mappa catastale, titolo di provenienza, eventuale contratto d’affitto. L’elenco è in [documenti per vendere un terreno](/guide/documenti-per-vendere-un-terreno).
3. **Certificato di destinazione urbanistica**: si chiede al Comune e va allegato all’atto: [il certificato](/guide/certificato-di-destinazione-urbanistica).
4. **Chi ha la prelazione**: l’affittuario coltivatore o il confinante coltivatore diretto. Se c’è, va informato prima di vendere: [prelazione agraria](/guide/prelazione-agraria).
5. **Preliminare** con il compratore e **notifica** a chi ha la prelazione, che ha 30 giorni per decidere: [come si notifica](/guide/notifica-della-prelazione-agraria).
6. **Rogito dal notaio**, con il prezzo e le dichiarazioni urbanistiche.

## Cosa cambia per chi compra

Chi compra paga l’imposta di registro: il 15% se non è coltivatore diretto o imprenditore agricolo professionale, con agevolazioni forti se lo è. Questo conta anche per te, perché decide quanto il compratore può spendere: [imposte sulla vendita di un terreno](/guide/tasse-vendita-terreno-agricolo).

## Cosa cambia per te

Se il terreno non è edificabile e lo possiedi da più di cinque anni, o l’hai ricevuto in eredità, di regola non paghi tasse sul guadagno: [plusvalenza](/guide/plusvalenza-vendita-terreno).

## Tipo per tipo

Vigneti, oliveti, boschi e terreni edificabili hanno regole proprie: le trovi nella sezione [guide sui tipi di terreno](/guide). I prezzi della tua regione sono nelle [pagine regionali](/regioni).
''')

g('quanto-vale-un-terreno-agricolo', 'Quanto vale un terreno agricolo: prezzi per ettaro in Italia e come si stima',
  'Secondo il CREA, nel 2024 un ettaro di terreno agricolo valeva in media 22.400 euro in Italia: 47.100 nel Nord-Est, 35.200 nel Nord-Ovest, 15.100 al Centro, 13.300 nel Meridione e 8.600 nelle Isole. Il valore del singolo terreno dipende da coltura, irrigazione, accesso, forma e zona.',
  'generale', 'Quanto vale',
  {'Media Italia 2024': '22.400 €/ha (CREA)', 'Nord-Est': '47.100 €/ha', 'Nord-Ovest': '35.200 €/ha', 'Centro': '15.100 €/ha', 'Meridione': '13.300 €/ha', 'Isole': '8.600 €/ha', 'Variazione 2024': '+1,0%'},
  [('Cos’è il valore agricolo medio (VAM)?', 'È il valore per ettaro che una commissione provinciale fissa ogni anno per regione agraria e tipo di coltura. È un riferimento ufficiale, ma non è il prezzo di mercato.'),
   ('Un terreno irriguo vale di più?', 'Sì: nei dati del CREA i seminativi irrigui hanno quotazioni sensibilmente più alte di quelli asciutti nella stessa zona.'),
   ('Si vende a metro quadro o a ettaro?', 'Per i terreni agricoli il riferimento è l’ettaro (10.000 metri quadri); per piccoli appezzamenti, orti e serre si parla anche di euro al metro quadro.')],
  ['crea', 'crea_pag', 'ade_vam'],
  '''
# Quanto vale un terreno agricolo: prezzi per ettaro in Italia e come si stima

**Il CREA, nella sua indagine annuale sul mercato fondiario, stima per il 2024 un valore medio di circa 22.400 euro per ettaro di superficie agricola in Italia, in crescita dell’1% sull’anno prima. Ma la media dice poco: tra un pascolo di montagna e un vigneto DOCG la differenza è di cento volte.**

## I valori medi per area e zona altimetrica

Valori in migliaia di euro per ettaro, anno 2024 (CREA, Tabella 1):

| Area | Montagna interna | Collina interna | Collina litoranea | Pianura | Media |
|---|---|---|---|---|---|
| Nord-Ovest | 12,6 | 34,0 | 107,3 | 43,7 | 35,2 |
| Nord-Est | 62,2 | 45,6 | 29,9 | 42,4 | 47,1 |
| Centro | 9,1 | 15,5 | 16,4 | 20,9 | 15,1 |
| Meridione | 6,7 | 13,0 | 16,5 | 18,2 | 13,3 |
| Isole | 5,9 | 7,8 | 8,6 | 13,7 | 8,6 |
| Italia | 18,9 | 16,9 | 14,3 | 33,5 | 22,4 |

I valori per la tua regione, con le quotazioni per coltura segnalate dal CREA, sono nelle [pagine regionali](/regioni).

## Cosa fa salire o scendere il prezzo

- **Coltura e denominazione**: un vigneto in zona DOC o DOCG vale molto più di un seminativo.
- **Irrigazione**: l’accesso all’acqua alza il valore dei seminativi.
- **Accesso e forma**: un terreno senza strada o molto frazionato trova pochi compratori.
- **Confinanti**: spesso il compratore migliore è chi coltiva il terreno accanto.
- **Affitto in corso**: un contratto lungo limita chi compra per coltivare.
- **Destinazione urbanistica**: se il piano regolatore prevede altri usi, il terreno non è più solo agricolo.
- **Danni da fauna selvatica**: il CREA segnala zone in cui i danni dei cinghiali deprezzano i terreni.

## I valori agricoli medi

L’Agenzia delle Entrate pubblica i **valori agricoli medi**, stabiliti ogni anno dalle commissioni provinciali per regione agraria e tipo di coltura. Sono un riferimento utile, ma restano valori amministrativi: per vendere conta il mercato.

## Come si fa una stima

Si parte dai prezzi di zona per la stessa coltura, si correggono per irrigazione, accesso, dimensione e stato degli impianti, e si confrontano con le vendite recenti. Se vuoi, la prima valutazione la facciamo noi, gratis.
''')

g('prelazione-agraria', 'Prelazione agraria: chi ha diritto di comprare per primo il tuo terreno',
  'Quando vendi un terreno agricolo, l’affittuario coltivatore (legge 590/1965, art. 8) e, se il fondo non è affittato, il confinante coltivatore diretto o IAP (legge 817/1971, art. 7) hanno diritto di comprarlo alle stesse condizioni. Vanno informati con il preliminare e hanno 30 giorni per decidere.',
  'prelazione', 'Prelazione agraria',
  {'Affittuario': 'coltivatore del fondo da almeno due anni (art. 8 L. 590/1965)', 'Confinante': 'coltivatore diretto o IAP, se sul fondo in vendita non ci sono affittuari', 'Termine': '30 giorni dalla notifica', 'Se non si notifica': 'riscatto entro un anno dalla trascrizione'},
  [('Il confinante ha sempre diritto di prelazione?', 'No: deve essere coltivatore diretto o imprenditore agricolo professionale e coltivare il fondo confinante; inoltre la prelazione del confinante non spetta se sul terreno in vendita ci sono affittuari, mezzadri, coloni o enfiteuti.'),
   ('Se ci sono più confinanti chi prevale?', 'La legge 36/2024 ha dato precedenza agli imprenditori agricoli giovani, tra i 18 e i 41 anni, con criteri per società e cooperative.'),
   ('La prelazione vale anche per i terreni edificabili?', 'No: è esclusa per i terreni che il piano regolatore destina a uso edilizio, industriale o turistico, oltre che per permute, vendite forzate ed espropri.')],
  ['l590', 'l817', 'dlgs99', 'l36_2024', 'ecnews_prel', 'qf_prel'],
  '''
# Prelazione agraria: chi ha diritto di comprare per primo il tuo terreno

**Se vendi un terreno agricolo, alcune persone hanno il diritto di comprarlo al posto del tuo compratore, allo stesso prezzo e alle stesse condizioni. È la prelazione agraria, e non rispettarla espone la vendita al riscatto anche un anno dopo il rogito.**

## Chi ha la prelazione

| Chi | Condizioni principali | Norma |
|---|---|---|
| Affittuario, mezzadro, colono | coltiva il fondo da almeno due anni, non ha venduto altri fondi rustici nel biennio, non supera con l’acquisto il triplo della superficie lavorabile dalla famiglia | legge 590/1965, art. 8 |
| Confinante | coltivatore diretto o imprenditore agricolo professionale che coltiva il fondo confinante; vale solo se sul terreno in vendita non ci sono affittuari | legge 817/1971, art. 7; D.Lgs. 99/2004 |

L’affittuario viene prima del confinante. Tra più confinanti, la legge 36/2024 dà la precedenza agli imprenditori agricoli giovani.

## Quando non c’è

La prelazione non si applica a **permute**, **vendite forzate**, procedure concorsuali, **espropri**, e ai terreni che il piano regolatore destina a uso **edilizio, industriale o turistico** (art. 8, legge 590/1965).

## Come funziona, in breve

1. Firmi un **preliminare** con il compratore, con prezzo e condizioni.
2. Lo **notifichi** con raccomandata a chi ha la prelazione: [come si fa](/guide/notifica-della-prelazione-agraria).
3. Chi ha la prelazione ha **30 giorni** per esercitarla o rinunciare.
4. Se la esercita, paga il prezzo nei termini di legge e compra lui.

## Se non la rispetti

Chi aveva diritto può **riscattare** il terreno da chi l’ha comprato, entro un anno dalla trascrizione della vendita, pagando lo stesso prezzo: [il riscatto agrario](/guide/riscatto-agrario). Per questo il notaio chiede sempre di verificare affittuari e confinanti.
''')

g('notifica-della-prelazione-agraria', 'Come si notifica la prelazione agraria: raccomandata, preliminare e 30 giorni',
  'La notifica della prelazione agraria (denuntiatio) si fa con raccomandata con avviso di ricevimento a chi ha il diritto, allegando il preliminare firmato con il nome del compratore, il prezzo, le condizioni e la clausola di prelazione. Chi la riceve ha 30 giorni per esercitarla o rinunciare.',
  'prelazione', 'La notifica',
  {'Forma': 'raccomandata con avviso di ricevimento', 'Allegato': 'preliminare firmato con compratore, prezzo, condizioni e clausola di prelazione', 'Termine': '30 giorni dalla ricezione', 'Pagamento': 'entro tre mesi dal trentesimo giorno, salvo accordi (EC News)'},
  [('Basta una telefonata al confinante?', 'No: la notifica va fatta per iscritto, con il preliminare allegato. Una comunicazione informale non fa decorrere i 30 giorni e lascia aperto il riscatto.'),
   ('Cosa succede se il confinante non risponde?', 'Se lascia passare i 30 giorni senza esercitare la prelazione, puoi vendere al tuo compratore alle condizioni notificate.'),
   ('Posso vendere a un prezzo più basso di quello notificato?', 'No: se vendi a condizioni più favorevoli di quelle notificate, chi aveva la prelazione può riscattare il terreno.')],
  ['l590', 'ecnews_prel'],
  '''
# Come si notifica la prelazione agraria: raccomandata, preliminare e 30 giorni

**La notifica, chiamata in gergo denuntiatio, è il passaggio che mette al sicuro la vendita. Si manda con raccomandata con avviso di ricevimento a chi ha la prelazione, allegando il preliminare già firmato con il compratore. Da quel momento chi la riceve ha 30 giorni per decidere.**

## Cosa deve contenere

- Il **preliminare firmato** con il compratore, o un contratto sotto condizione sospensiva.
- Il **nome del compratore**, il **prezzo** e tutte le **condizioni** (tempi, pagamento).
- La **clausola di prelazione**, cioè l’indicazione che il contratto è condizionato al mancato esercizio del diritto.

## Cosa succede dopo

| Se chi ha la prelazione… | Allora |
|---|---|
| la esercita nei 30 giorni | si conclude la vendita con lui, alle stesse condizioni del preliminare |
| rinuncia o non risponde | puoi vendere al tuo compratore, alle condizioni notificate |
| la esercita ma non paga nei termini | la prelazione decade |

Secondo EC News, il prezzo va pagato entro tre mesi dal trentesimo giorno dalla notifica, salvo accordi diversi; il termine è sospeso, per non più di un anno, se chi compra ha chiesto un mutuo ammesso all’istruttoria.

## Gli errori che costano

- Notificare un prezzo più alto di quello poi scritto nel rogito.
- Dimenticare uno dei confinanti coltivatori.
- Non conservare la ricevuta di ritorno della raccomandata.

In tutti questi casi resta aperto il [riscatto](/guide/riscatto-agrario) per un anno dalla trascrizione.
''')

g('riscatto-agrario', 'Riscatto agrario: cosa succede se la prelazione non viene rispettata',
  'Se il terreno viene venduto senza notificare la prelazione, o a un prezzo più basso di quello notificato, l’affittuario o il confinante con il diritto può riscattarlo da chi l’ha comprato entro un anno dalla trascrizione della vendita, pagando lo stesso prezzo.',
  'prelazione', 'Riscatto',
  {'Chi può riscattare': 'chi aveva il diritto di prelazione', 'Termine': 'un anno dalla trascrizione della compravendita', 'Prezzo': 'quello indicato nell’atto'},
  [('Il riscatto annulla la vendita?', 'Chi riscatta subentra al compratore nell’acquisto, pagando il prezzo dell’atto. Il compratore perde il terreno e può rivalersi verso chi ha venduto.'),
   ('Come si evita il riscatto?', 'Notificando correttamente il preliminare a tutti quelli che hanno la prelazione e vendendo alle stesse condizioni notificate.')],
  ['l590', 'l817', 'qf_prel'],
  '''
# Riscatto agrario: cosa succede se la prelazione non viene rispettata

**Il riscatto è la conseguenza di una prelazione saltata. Se il terreno viene venduto senza notifica, o a condizioni migliori di quelle notificate, chi aveva la prelazione può prenderselo dal compratore entro un anno dalla trascrizione, pagando il prezzo scritto nell’atto (legge 590/1965, art. 8).**

## Quando scatta

- **Nessuna notifica** a chi aveva la prelazione.
- **Prezzo nell’atto più basso** di quello notificato, o condizioni più favorevoli.
- **Notifica a uno solo** di più titolari.

## Chi ci rimette

Il compratore perde il terreno e chi ha venduto rischia di doverlo risarcire. Per questo un compratore serio, e il suo notaio, chiedono le prove della notifica o della rinuncia prima del rogito.

## Come proteggersi

1. Verifica **chi coltiva** il terreno e **chi coltiva i fondi confinanti**, e con quale qualifica.
2. **Notifica** il preliminare a tutti con raccomandata: [come si fa](/guide/notifica-della-prelazione-agraria).
3. Se possibile, fai firmare una **rinuncia** espressa.
4. Nel rogito riporta **lo stesso prezzo** notificato.
''')

g('certificato-di-destinazione-urbanistica', 'Certificato di destinazione urbanistica: quando serve per vendere un terreno',
  'Per vendere un terreno, l’atto deve avere allegato il certificato di destinazione urbanistica (CDU) rilasciato dal Comune, che indica cosa prevede il piano regolatore per quelle particelle. Senza, l’atto è nullo (D.P.R. 380/2001, art. 30). Il certificato vale un anno.',
  'documenti', 'Certificato urbanistico',
  {'Chi lo rilascia': 'il Comune, ufficio urbanistica', 'Validità': 'un anno, se non cambiano gli strumenti urbanistici', 'Termine di rilascio': '30 giorni dalla domanda', 'Senza': 'atto nullo'},
  [('Serve il CDU anche per un piccolo terreno vicino a casa?', 'Non serve per le aree di pertinenza di un edificio censito al catasto urbano, se inferiori a 5.000 metri quadri (art. 30 D.P.R. 380/2001).'),
   ('E se il Comune non risponde?', 'Se il certificato non viene rilasciato entro 30 giorni, può essere sostituito da una dichiarazione di chi vende che attesta l’avvenuta richiesta e la destinazione urbanistica.')],
  ['dpr380'],
  '''
# Certificato di destinazione urbanistica: quando serve per vendere un terreno

**Il certificato di destinazione urbanistica dice cosa prevede il piano regolatore per le particelle che vendi: agricole, edificabili, vincolate. L’articolo 30 del D.P.R. 380/2001 richiede di allegarlo agli atti che trasferiscono terreni, pena la nullità.**

## Come si chiede

1. Domanda all’**ufficio urbanistica del Comune**, con i dati catastali (foglio e particelle).
2. Pagamento dei **diritti di segreteria**, che fissa ciascun Comune.
3. Rilascio entro **30 giorni**.

## Quanto dura

Un **anno** dal rilascio, se nel frattempo non cambiano gli strumenti urbanistici. Nel rogito chi vende dichiara che non ci sono state modifiche.

## Quando non serve

Per le **aree di pertinenza** di un edificio censito al catasto urbano, se inferiori a 5.000 metri quadri.

## Perché conta nel prezzo

Il certificato dice al compratore se il terreno è solo agricolo o ha anche altri usi possibili, se ricade in zone vincolate e se la [prelazione agraria](/guide/prelazione-agraria) si applica: per i terreni destinati dal piano a uso edilizio, industriale o turistico non c’è.
''')

g('tasse-vendita-terreno-agricolo', 'Tasse sulla vendita di un terreno agricolo: registro, piccola proprietà contadina e chi paga',
  'Chi compra un terreno agricolo senza essere coltivatore diretto o IAP paga l’imposta di registro al 15%. Coltivatori diretti e IAP iscritti alla previdenza agricola, e i giovani under 40 che si impegnano a diventarlo, hanno la piccola proprietà contadina: registro e ipotecaria fisse e catastale all’1%.',
  'fisco', 'Imposte',
  {'Compratore non agricoltore': 'registro 15%', 'Coltivatore diretto o IAP senza agevolazione': 'registro 9%', 'Piccola proprietà contadina': 'registro e ipotecaria fisse, catastale 1%', 'Decadenza': 'se il terreno si rivende o non si coltiva più entro 5 anni'},
  [('Chi paga le tasse quando si vende un terreno?', 'Le imposte sull’atto le paga, di regola, chi compra. Chi vende paga eventualmente le tasse sulla plusvalenza.'),
   ('Un under 40 può avere la piccola proprietà contadina?', 'Sì: le persone fisiche con meno di 40 anni che dichiarano nell’atto di voler ottenere l’iscrizione come coltivatore diretto o IAP entro 24 mesi (Testo unico dell’imposta di registro, art. 173).')],
  ['if_registro', 'tu_registro', 'l25_2010', 'dpr131'],
  '''
# Tasse sulla vendita di un terreno agricolo: registro, piccola proprietà contadina e chi paga

**Le imposte sull’atto di vendita di un terreno agricolo le paga di regola chi compra, e cambiano molto in base a chi è. Per chi non è agricoltore l’imposta di registro è al 15%; per coltivatori diretti e IAP c’è la piccola proprietà contadina, con imposte quasi simboliche.**

## Le imposte di chi compra

| Chi compra | Registro | Ipotecaria e catastale |
|---|---|---|
| Non coltivatore diretto né IAP | 15% | in misura fissa |
| Coltivatore diretto o IAP, senza piccola proprietà contadina | 9% | in misura fissa |
| Con piccola proprietà contadina | misura fissa | ipotecaria fissa, catastale 1% |

Fonti: Informazione Fiscale sulla Tariffa dell’imposta di registro; Testo unico dell’imposta di registro (D.Lgs. 123/2025), art. 173, per la piccola proprietà contadina.

## Chi ha la piccola proprietà contadina

- **Coltivatori diretti e IAP** iscritti alla gestione previdenziale agricola.
- **Persone fisiche under 40** che dichiarano nell’atto di voler ottenere quell’iscrizione entro 24 mesi.
- Il **coniuge o i parenti in linea retta** conviventi, già proprietari di terreni agricoli.

L’agevolazione si perde se entro **cinque anni** il terreno viene rivenduto o non viene più coltivato direttamente.

## Perché interessa a chi vende

Il compratore ragiona sul costo totale. Un coltivatore diretto che può usare l’agevolazione risparmia molto rispetto a un investitore: spesso è lui il compratore più forte. Per le tue tasse, invece, vedi la [plusvalenza](/guide/plusvalenza-vendita-terreno).

Per una stima immediata usa il [calcolo delle imposte sull’acquisto](/calcolo-imposte-terreno). Le regole fiscali cambiano spesso: il calcolo va confermato dal notaio prima del rogito.
''')

g('plusvalenza-vendita-terreno', 'Plusvalenza sulla vendita di un terreno: quando si paga e quanto',
  'Per un privato, il guadagno sulla vendita di un terreno agricolo non edificabile è tassato solo se il terreno è stato comprato da non più di cinque anni; se è stato ereditato non si paga. La vendita di terreni edificabili è invece sempre tassata (TUIR, art. 67). Si può chiedere al notaio l’imposta sostitutiva del 26%.',
  'fisco', 'Plusvalenza',
  {'Terreno agricolo comprato da più di 5 anni': 'nessuna tassa sulla plusvalenza', 'Comprato da meno di 5 anni': 'plusvalenza tassata', 'Ricevuto in eredità': 'non tassato (terreni non edificabili)', 'Terreno edificabile': 'sempre tassato', 'Imposta sostitutiva': '26%, tramite il notaio'},
  [('Ho ereditato un terreno agricolo: pago tasse se lo vendo?', 'Per i terreni non edificabili ricevuti in successione, la plusvalenza non è tassata.'),
   ('Come si calcola la plusvalenza?', 'Prezzo di vendita meno prezzo di acquisto, aumentato delle spese documentate inerenti al terreno.')],
  ['tuir67', 'l266'],
  '''
# Plusvalenza sulla vendita di un terreno: quando si paga e quanto

**Per un privato la regola è semplice: se vendi un terreno agricolo non edificabile che hai comprato da più di cinque anni, o che hai ereditato, sul guadagno non paghi tasse. Se è edificabile, invece, la plusvalenza è sempre tassata (TUIR, art. 67, comma 1, lettera b).**

## I casi

| Terreno | Plusvalenza tassata? |
|---|---|
| Agricolo, comprato da più di 5 anni | No |
| Agricolo, comprato da 5 anni o meno | Sì |
| Agricolo, ricevuto in eredità | No |
| Edificabile, in qualsiasi caso | Sì |

## Come si paga

La plusvalenza entra nel reddito della dichiarazione, oppure si può chiedere al notaio di applicare l’**imposta sostitutiva del 26%** al momento del rogito (legge 266/2005, art. 1, comma 496).

## Come si calcola

Prezzo di vendita meno costo di acquisto, aumentato delle spese documentate inerenti al terreno. Per i terreni ricevuti in donazione si guarda al costo di chi aveva donato.

## Le imprese agricole

Se il terreno è un bene di un’impresa, valgono le regole del reddito d’impresa o agrario: serve il commercialista.

Per i terreni edificabili vedi anche [vendere un terreno edificabile](/guide/vendere-un-terreno-edificabile).
''')

g('vendere-un-terreno-affittato', 'Vendere un terreno affittato: contratto, prelazione e prezzo',
  'Un terreno agricolo affittato si può vendere, ma il contratto continua con chi compra e l’affittuario coltivatore ha diritto di prelazione se coltiva il fondo da almeno due anni. Per questo il preliminare va notificato prima a lui.',
  'prelazione', 'Terreno affittato',
  {'Contratto': 'continua con chi compra', 'Prelazione': 'all’affittuario coltivatore da almeno due anni', 'Norme': 'legge 590/1965, art. 8; legge 203/1982 sui contratti agrari'},
  [('L’affittuario può impedire la vendita?', 'No, ma può comprare al tuo posto il terreno alle stesse condizioni, se ha i requisiti della prelazione.'),
   ('Un terreno affittato vale meno?', 'Per chi vuole coltivarlo subito sì, perché deve aspettare la scadenza. Per l’affittuario stesso è spesso il miglior acquisto possibile.')],
  ['l590', 'l203'],
  '''
# Vendere un terreno affittato: contratto, prelazione e prezzo

**Se il terreno è affittato, chi compra si prende anche il contratto d’affitto fino alla scadenza. E l’affittuario coltivatore ha il diritto di comprare per primo: il preliminare va notificato a lui, che ha 30 giorni per decidere.**

## Cosa controllare

- **Il contratto**: durata, scadenza, canone, eventuali accordi in deroga firmati con l’assistenza delle organizzazioni agricole (legge 203/1982).
- **Da quanto coltiva**: la prelazione spetta a chi coltiva il fondo da almeno due anni.
- **Chi è**: coltivatore diretto, impresa, società.

## Le strade possibili

1. **Vendere all’affittuario**: spesso è il compratore più motivato e la trattativa è diretta.
2. **Vendere a un terzo** notificando la prelazione all’affittuario: [la notifica](/guide/notifica-della-prelazione-agraria).
3. **Aspettare la scadenza** e vendere il terreno libero.

## Il confinante

Se il terreno è affittato, il **confinante non ha prelazione**: la legge 817/1971 la esclude quando sul fondo ci sono affittuari.
''')

g('vendere-un-terreno-ereditato', 'Vendere un terreno ereditato: successione, accettazione e coeredi',
  'Per vendere un terreno ricevuto in eredità servono la dichiarazione di successione, la voltura catastale e la trascrizione dell’accettazione dell’eredità. Se gli eredi sono più di uno devono firmare tutti, e chi vende la propria quota deve offrirla prima agli altri coeredi (art. 732 c.c.).',
  'documenti', 'Terreno ereditato',
  {'Documenti': 'dichiarazione di successione, voltura, accettazione trascritta', 'Coeredi': 'firmano tutti per vendere l’intero terreno', 'Quota': 'prelazione degli altri coeredi (art. 732 c.c.)', 'Tasse': 'plusvalenza non tassata per i terreni non edificabili'},
  [('Posso vendere solo la mia parte del terreno ereditato?', 'Sì, ma prima della divisione gli altri coeredi hanno diritto di prelazione sulla tua quota (art. 732 c.c.).'),
   ('Serve l’accettazione dell’eredità?', 'Sì: per vendere va trascritta l’accettazione, espressa o tacita (art. 2648 c.c.). Di solito ci pensa il notaio nell’atto.')],
  ['cc732', 'cc2648', 'cc1100', 'tuir67'],
  '''
# Vendere un terreno ereditato: successione, accettazione e coeredi

**Un terreno ereditato si vende come gli altri, ma prima la catena dei passaggi deve essere completa: dichiarazione di successione, voltura catastale e trascrizione dell’accettazione dell’eredità (art. 2648 del Codice civile). Se gli eredi sono più di uno, servono le firme di tutti.**

## I documenti in più

- **Dichiarazione di successione** presentata all’Agenzia delle Entrate.
- **Voltura catastale** a nome degli eredi.
- **Accettazione dell’eredità trascritta**: senza, il compratore non ha una provenienza sicura.

## Se gli eredi sono più di uno

| Cosa vuoi fare | Cosa serve |
|---|---|
| Vendere tutto il terreno | la firma di tutti i comproprietari |
| Vendere solo la tua quota a un estraneo | offrirla prima agli altri coeredi, che hanno la prelazione (art. 732 c.c.) |
| Uscire dalla comunione | divisione, anche giudiziale |

Approfondisci in [vendere un terreno in comproprietà](/guide/vendere-un-terreno-in-comproprieta).

## Tasse

Per i terreni agricoli non edificabili ricevuti in eredità **non si paga** la plusvalenza: [i casi](/guide/plusvalenza-vendita-terreno).

## Prelazione agraria

Vale anche per i terreni ereditati: se c’è un affittuario o un confinante coltivatore, va notificata: [prelazione agraria](/guide/prelazione-agraria).
''')

g('vendere-un-terreno-in-comproprieta', 'Vendere un terreno in comproprietà: firme, quote e divisione',
  'Per vendere un terreno in comproprietà serve il consenso di tutti i comproprietari. Ciascuno può vendere la propria quota, ma se la comproprietà nasce da un’eredità non ancora divisa gli altri coeredi hanno la prelazione (art. 732 c.c.). In caso di disaccordo si può chiedere la divisione.',
  'documenti', 'Comproprietà',
  {'Vendita dell’intero': 'firma di tutti i comproprietari', 'Vendita della quota': 'libera, salvo prelazione dei coeredi', 'Disaccordo': 'divisione, anche davanti al giudice'},
  [('Un comproprietario può bloccare la vendita?', 'Può non firmare la vendita dell’intero terreno. In quel caso gli altri possono vendere le proprie quote o chiedere la divisione.'),
   ('Chi compra una quota di terreno?', 'Spesso gli altri comproprietari o i confinanti; per un estraneo una quota indivisa interessa poco, e il prezzo ne risente.')],
  ['cc1100', 'cc732'],
  '''
# Vendere un terreno in comproprietà: firme, quote e divisione

**Quando un terreno appartiene a più persone, la regola della comunione (artt. 1100 e seguenti del Codice civile) è chiara: per vendere l’intero servono tutte le firme. Ciascuno può però vendere la propria quota.**

## Le strade

1. **Vendita concordata dell’intero**: la soluzione che realizza il prezzo migliore.
2. **Vendita della quota** agli altri comproprietari, che di solito sono i compratori più interessati.
3. **Vendita della quota a un terzo**: possibile, ma se la comunione nasce da un’eredità non divisa va prima offerta ai coeredi (art. 732 c.c.).
4. **Divisione**: in natura, se il terreno si può frazionare, o con vendita e riparto del ricavato.

## Il frazionamento

Se il terreno si divide in parti, serve un **tipo di frazionamento** catastale redatto da un tecnico: [frazionamento](/guide/frazionamento-di-un-terreno).

## La prelazione agraria

Si applica anche alle vendite in comproprietà, se ci sono affittuari o confinanti coltivatori: [prelazione agraria](/guide/prelazione-agraria).
''')

g('documenti-per-vendere-un-terreno', 'Documenti per vendere un terreno agricolo: l’elenco completo',
  'Per vendere un terreno servono il titolo di provenienza, la visura e l’estratto di mappa catastale, il certificato di destinazione urbanistica, l’eventuale contratto d’affitto, i dati di chi ha la prelazione e, per i terreni ereditati, successione e accettazione dell’eredità.',
  'documenti', 'Documenti',
  {'Proprietà': 'atto di provenienza, successione', 'Catasto': 'visura ed estratto di mappa', 'Comune': 'certificato di destinazione urbanistica', 'Prelazione': 'contratti d’affitto, elenco dei confinanti'},
  [('Dove si prende la visura catastale di un terreno?', 'All’Agenzia delle Entrate, anche online con i servizi catastali, indicando Comune, foglio e particella.'),
   ('Servono i titoli PAC?', 'Non sono necessari per vendere il terreno, ma se li hai e il compratore è un agricoltore conviene parlarne: sono dell’agricoltore, non del terreno.')],
  ['dpr380', 'cc2648', 'l590'],
  '''
# Documenti per vendere un terreno agricolo: l’elenco completo

**Prepararli prima di cercare il compratore evita sorprese al rogito e ritardi sulla prelazione. Ecco cosa ti chiederanno il compratore e il notaio.**

## Proprietà

- **Atto di provenienza**: compravendita, donazione o successione.
- Per i terreni ereditati: **dichiarazione di successione** e **accettazione** trascritta: [terreno ereditato](/guide/vendere-un-terreno-ereditato).

## Catasto

- **Visura catastale** aggiornata, con qualità di coltura e classe.
- **Estratto di mappa**, per confini, forma e accessi.
- Eventuale **frazionamento** se vendi solo una parte: [frazionamento](/guide/frazionamento-di-un-terreno).

## Comune

- **Certificato di destinazione urbanistica**, valido un anno: [il certificato](/guide/certificato-di-destinazione-urbanistica).

## Prelazione

- **Contratto d’affitto** in corso, se c’è.
- **Confinanti**: chi sono e se coltivano: [prelazione agraria](/guide/prelazione-agraria).

## Utili al prezzo

- **Pozzi, concessioni d’acqua e consorzi di bonifica**: l’irrigazione alza il valore.
- **Impianti** (vigneto, frutteto, oliveto) con età e varietà.
- **Fabbricati rurali**, con la loro situazione catastale.
''')

g('frazionamento-di-un-terreno', 'Frazionamento di un terreno: quando serve per vendere una parte',
  'Per vendere solo una parte di una particella serve un frazionamento catastale: un tecnico abilitato fa il rilievo e presenta all’Agenzia delle Entrate il tipo di frazionamento, che crea le nuove particelle da indicare nell’atto.',
  'documenti', 'Frazionamento',
  {'Chi lo fa': 'geometra, agronomo o altro tecnico abilitato', 'Dove': 'catasto, Agenzia delle Entrate', 'Quando': 'prima del rogito, se si vende una parte di particella'},
  [('Serve il frazionamento se vendo una particella intera?', 'No: il frazionamento serve solo per dividere una particella.'),
   ('Il frazionamento cambia la destinazione urbanistica?', 'No: il certificato di destinazione urbanistica andrà chiesto per le nuove particelle.')],
  ['dpr380'],
  '''
# Frazionamento di un terreno: quando serve per vendere una parte

**Se vendi un pezzo di una particella catastale, quel pezzo deve diventare una particella a sé prima del rogito. Lo fa un tecnico abilitato con il frazionamento, che dopo il rilievo in campo viene presentato al catasto dell’Agenzia delle Entrate.**

## I passaggi

1. **Accordo** con il compratore su quale parte vendere.
2. **Rilievo** del tecnico e redazione del tipo di frazionamento.
3. **Presentazione** al catasto: nascono le nuove particelle.
4. **Certificato di destinazione urbanistica** per le nuove particelle: [il certificato](/guide/certificato-di-destinazione-urbanistica).
5. **Rogito** con i nuovi identificativi.

## Cosa valutare prima

- **Accesso**: la parte che resti e quella che vendi devono avere entrambe una strada, o servirà una servitù.
- **Irrigazione**: pozzi e canali vanno attribuiti.
- **Prelazione**: si applica anche alla vendita di una parte.
''')

g('vendere-un-terreno-edificabile', 'Vendere un terreno edificabile: tasse, IVA e differenze con l’agricolo',
  'Un terreno edificabile secondo il piano regolatore segue regole diverse da quello agricolo: niente prelazione agraria, plusvalenza sempre tassata anche dopo cinque anni o se ereditato, IVA se vende un’impresa. Serve comunque il certificato di destinazione urbanistica.',
  'tipi', 'Terreno edificabile',
  {'Prelazione agraria': 'non si applica', 'Plusvalenza': 'sempre tassata', 'Imposta sostitutiva': '26% tramite il notaio', 'Documento': 'certificato di destinazione urbanistica'},
  [('Un terreno ereditato edificabile paga la plusvalenza?', 'Sì: per i terreni edificabili la plusvalenza è tassata in ogni caso, con il valore dichiarato in successione come costo di partenza.'),
   ('Chi decide se un terreno è edificabile?', 'Il piano regolatore del Comune: lo dice il certificato di destinazione urbanistica.')],
  ['tuir67', 'l266', 'dpr380', 'l590'],
  '''
# Vendere un terreno edificabile: tasse, IVA e differenze con l’agricolo

**Se il piano regolatore destina il terreno all’edificazione, la vendita cambia: non c’è prelazione agraria, la plusvalenza è sempre tassata e il valore dipende da cosa e quanto si può costruire.**

## Le differenze

| | Agricolo | Edificabile |
|---|---|---|
| Prelazione agraria | sì, se ci sono affittuari o confinanti coltivatori | no (art. 8, legge 590/1965) |
| Plusvalenza per il privato | solo se comprato da 5 anni o meno | sempre (TUIR, art. 67) |
| Valore | coltura, acqua, zona | indici edificatori, oneri, zona |

## Come si stabilisce

Lo dice il [certificato di destinazione urbanistica](/guide/certificato-di-destinazione-urbanistica). Contano anche indici, vincoli e strumenti attuativi richiesti.

## Tasse

La plusvalenza si paga con la dichiarazione o con l’**imposta sostitutiva del 26%** al rogito: [plusvalenza](/guide/plusvalenza-vendita-terreno). Se vende un’impresa, si applica l’IVA.
''')

g('vendere-un-vigneto', 'Vendere un vigneto: valore, denominazione e autorizzazioni di impianto',
  'Un vigneto vale molto più di un seminativo, soprattutto in zona DOC o DOCG: il CREA segnala quotazioni dai 30.000 euro per ettaro fino a centinaia di migliaia nelle zone più pregiate. Il vigneto impiantato passa con il terreno e va aggiornato lo schedario viticolo.',
  'tipi', 'Vigneto',
  {'Valore': 'dipende da denominazione, età, resa, esposizione', 'Esempi CREA 2024': 'Barbera 28.000–50.000 €/ha; Conegliano Valdobbiadene DOCG 350.000–500.000 €/ha', 'Autorizzazioni': 'impianti viticoli regolati dal Reg. UE 1308/2013'},
  [('Le autorizzazioni per piantare vigneti si vendono con il terreno?', 'Il vigneto già impiantato passa con il terreno. Le autorizzazioni per nuovi impianti, invece, seguono le regole del Regolamento UE 1308/2013 e delle Regioni: va verificato caso per caso.'),
   ('Cosa chiede chi compra un vigneto?', 'Denominazione rivendicabile, età e varietà del vigneto, rese, stato dei sostegni e dell’impianto, iscrizione allo schedario viticolo.')],
  ['reg1308', 'crea'],
  '''
# Vendere un vigneto: valore, denominazione e autorizzazioni di impianto

**Il vigneto è la coltura che vale di più sul mercato fondiario italiano. Il valore dipende soprattutto dalla denominazione che si può rivendicare con quell’uva, poi da età, varietà, esposizione e possibilità di meccanizzare.**

## Alcune quotazioni del CREA (2024)

| Zona | Valore per ettaro |
|---|---|
| Piemonte, vigneti a Barbera | 28.000–50.000 € |
| Colline del Soligo, Conegliano Valdobbiadene DOCG | 350.000–500.000 € |
| Montalcino, Brunello | 250.000–1.000.000 € |
| Val di Chiana, DOC | circa 41.500 € |
| Pendici dell’Etna, DOC | media circa 60.000 € |
| Calabria, DOC | media circa 27.000 € |

Le quotazioni della tua regione sono nelle [pagine regionali](/regioni).

## Cosa preparare

- **Schedario viticolo** e fascicolo aziendale aggiornati.
- **Denominazione**: DOC, DOCG o IGT rivendicabile.
- **Età e varietà** del vigneto, sesto d’impianto, stato dei sostegni.
- **Rese** degli ultimi anni.

## Autorizzazioni

Gli impianti viticoli sono regolati dal Regolamento UE 1308/2013 e dalle norme regionali. Il vigneto in produzione passa con il terreno; per le autorizzazioni ancora da usare serve una verifica con la Regione.
''')

g('vendere-un-oliveto', 'Vendere un oliveto: valore e regole sugli ulivi',
  'Un oliveto vale in genere tra 10.000 e 30.000 euro per ettaro secondo le quotazioni regionali del CREA, con punte più alte in zone di pregio. Gli ulivi non si possono abbattere liberamente: serve l’autorizzazione prevista dalle norme nazionali e regionali.',
  'tipi', 'Oliveto',
  {'Esempi CREA 2024': 'Umbria 12.000–20.000 €/ha; Valdinievole 20.000–38.000 €/ha; Calabria 15.000–19.000 €/ha', 'Abbattimento': 'soggetto ad autorizzazione'},
  [('Chi compra un oliveto può abbattere gli ulivi?', 'Non liberamente: l’abbattimento degli ulivi è soggetto ad autorizzazione secondo le norme nazionali e regionali. Va detto al compratore che pensa ad altri usi.')],
  ['crea'],
  '''
# Vendere un oliveto: valore e regole sugli ulivi

**Gli oliveti hanno un mercato più stabile dei vigneti. Il CREA segnala per il 2024 valori che vanno, a seconda della regione, da circa 9.000 euro per ettaro nelle zone interne della Sardegna fino a oltre 30.000 euro nelle zone collinari più vocate della Toscana.**

## Alcune quotazioni del CREA (2024)

| Zona | Valore per ettaro |
|---|---|
| Umbria | 12.000–20.000 € |
| Valdinievole (Toscana) | 20.000–38.000 € |
| Colline litoranee del Chietino | 18.000–19.000 € |
| Calabria | 15.000–19.000 € |
| Sardegna | 9.000–16.000 € |

## Cosa conta nel prezzo

- **Età, varietà e sesto** degli alberi.
- **Irrigazione** e possibilità di meccanizzare la raccolta.
- **Denominazione** dell’olio (DOP, IGP) della zona.
- **Accesso** e vicinanza a frantoi.

## Gli ulivi non si abbattono liberamente

L’abbattimento degli ulivi è soggetto ad autorizzazione: chi compra per un uso diverso dalla coltivazione deve saperlo prima.
''')

g('vendere-un-bosco', 'Vendere un bosco: vincoli, valore e cosa controllare',
  'I boschi sono tutelati per legge dal punto di vista paesaggistico (D.Lgs. 42/2004, art. 142) e spesso ricadono nel vincolo idrogeologico. Il CREA segnala valori molto variabili: per esempio 8.000–24.000 euro per ettaro in Trentino-Alto Adige e circa 25.000 nel Vicentino.',
  'tipi', 'Bosco',
  {'Tutela': 'paesaggistica per legge (D.Lgs. 42/2004, art. 142)', 'Vincolo idrogeologico': 'R.D. 3267/1923, in molte zone', 'Gestione': 'Testo unico foreste (D.Lgs. 34/2018) e regole regionali'},
  [('Chi compra un bosco?', 'Imprese forestali, aziende agricole confinanti, chi produce legna da ardere e privati interessati alla montagna.'),
   ('Nel bosco si può costruire?', 'I boschi sono aree tutelate per legge: qualunque intervento richiede autorizzazioni e spesso non è possibile.')],
  ['dlgs42', 'rd3267', 'dlgs34', 'crea'],
  '''
# Vendere un bosco: vincoli, valore e cosa controllare

**Un bosco si vende come terreno, ma con un carico di regole in più: è tutelato per legge dal punto di vista paesaggistico (D.Lgs. 42/2004, art. 142), spesso ricade nel vincolo idrogeologico (R.D. 3267/1923) e il taglio segue il Testo unico foreste e le regole regionali.**

## Quanto vale

Il CREA segnala valori molto diversi tra zone: in Trentino-Alto Adige i valori più comuni vanno da 8.000 a 24.000 euro per ettaro, nel Vicentino circa 25.000; in Gallura una sughereta vale intorno a 2.500 euro. Contano accesso, specie, età del soprassuolo e piani di taglio.

## Cosa controllare

- **Vincoli** risultanti dal certificato di destinazione urbanistica.
- **Accesso** con mezzi forestali.
- **Tagli** recenti e autorizzazioni.
- **Usi civici** o servitù.
''')

if __name__ == '__main__':
    for x in G:
        meta = {k: x[k] for k in ('titolo', 'descrizione', 'tema', 'breve', 'dati', 'faq', 'fonti')}
        meta['slug'] = x['slug']
        scrivi('guide', x['slug'], meta, x['corpo'])
    print(len(G), 'guide')
