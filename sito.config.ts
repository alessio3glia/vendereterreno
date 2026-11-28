// Configurazione di vendiattivita.com. Il resto del codice viene da aprireattivita.com (modello geo-sito).

export type Tema = { nome: string; descrizione: string }
export type Servizio = { slug: string; nome: string; breve: string }
export type Campo = { nome: string; etichetta: string; tipo?: 'text' | 'select' | 'textarea'; opzioni?: string[]; obbligatorio?: boolean; inApertura?: boolean }

export const SITO_CONFIG = {
  nome: 'Vendere Terreno',
  dominio: 'www.vendereterreno.com',
  descrizione:
    'Come vendere un terreno agricolo in Italia: quanto vale regione per regione secondo il CREA, prelazione agraria, certificato di destinazione urbanistica, imposte e plusvalenza. Con una valutazione gratuita e la vendita seguita da noi.',
  claim: 'Vendere un terreno agricolo, al giusto prezzo',
  sottotitolo:
    'Quanto vale il tuo terreno, chi ha diritto di prelazione, quali documenti servono e quanto si paga di tasse: spiegato con le fonti ufficiali. E se vuoi, ce ne occupiamo noi.',
  inCostruzione: false,

  stile: {
    font: 'public-sans' as 'archivo' | 'public-sans',
    inchiostro: '#2A2118',
    accento: '#7A4E25',
    segnale: '#D9B45A',
    superficie: '#F7F3EC',
    linea: '#E6DCCB',
  },
  decoro: 'checklist' as 'rotta' | 'checklist',

  home: {
    fatti: [
      { valore: '22.400 €', testo: 'valore medio di un ettaro agricolo in Italia nel 2024 (CREA)' },
      { valore: '30 giorni', testo: 'per l’affittuario o il confinante per esercitare la prelazione' },
      { valore: '15%', testo: 'imposta di registro per chi compra senza essere coltivatore diretto' },
      { valore: 'Gratis', testo: 'la prima valutazione, senza impegno' },
    ],
    passi: [
      { titolo: 'Ci descrivi il terreno', testo: 'Dove si trova, quanti ettari, coltura e se è affittato.' },
      { titolo: 'Valutazione gratuita', testo: 'Un prezzo realistico, con i valori della tua zona.' },
      { titolo: 'Prelazione e documenti', testo: 'Verifichiamo chi ha diritto di prelazione e prepariamo i documenti.' },
      { titolo: 'Firmi dal notaio', testo: 'Seguiamo la vendita fino al rogito.' },
    ],
    prezzi: null as null | { titolo: string; righe: [string, string][]; nota: string },
    checklist: ['Valutazione', 'Visura e mappa catastale', 'Certificato di destinazione urbanistica', 'Prelazione agraria', 'Preliminare', 'Rogito dal notaio'] as string[],
  },

  autore: { nome: 'Redazione Vendere Terreno', ruolo: 'Guide basate su norme, dati CREA e fonti ufficiali' },

  organizzazione: {
    ragioneSociale: 'AJA Consulting S.r.l.',
    piva: '17991931001',
    indirizzo: 'Via Muzio Scevola 119, 00181 Roma',
    citta: 'Roma',
    email: 'info@vendereterreno.com',
    telefono: '',
    whatsapp: '',
    areaServita: 'IT',
  },

  crm: { pipeline: 'Vendita terreni', fonte: 'Sito vendereterreno.com' },

  luoghi: { base: 'valori-agricoli-medi', nome: 'Provincia', titoloElenco: 'Valori agricoli medi per provincia' },

  temi: {
    generale: { nome: 'Per iniziare', descrizione: 'Il percorso completo: dalla valutazione al rogito.' },
    prelazione: { nome: 'Prelazione', descrizione: 'Affittuario, confinante, coerede: chi ha diritto di comprare per primo.' },
    fisco: { nome: 'Tasse', descrizione: 'Imposta di registro, plusvalenza, IMU.' },
    documenti: { nome: 'Documenti', descrizione: 'Catasto, certificato di destinazione urbanistica, frazionamento.' },
    tipi: { nome: 'Tipi di terreno', descrizione: 'Vigneti, oliveti, boschi, terreni edificabili.' },
  } as Record<string, Tema>,

  servizi: [] as Servizio[],

  campiModulo: [
    { nome: 'tipo', etichetta: 'Che terreno vuoi vendere', tipo: 'select', opzioni: ['Seminativo', 'Vigneto', 'Oliveto', 'Frutteto', 'Bosco', 'Pascolo o prato', 'Terreno con fabbricati rurali', 'Terreno edificabile', 'Altro'], obbligatorio: true, inApertura: true },
    { nome: 'zona', etichetta: 'Comune o provincia', obbligatorio: true, inApertura: true },
    { nome: 'ettari', etichetta: 'Superficie (ettari o metri quadri)', obbligatorio: false },
    { nome: 'affitto', etichetta: 'Il terreno è affittato?', tipo: 'select', opzioni: ['No', 'Sì, a un coltivatore', 'Non lo so'], obbligatorio: false },
    { nome: 'quando', etichetta: 'Quando vuoi vendere', tipo: 'select', opzioni: ['Il prima possibile', 'Entro sei mesi', 'Entro un anno', 'Sto solo valutando'], obbligatorio: false },
    { nome: 'note', etichetta: 'Altre informazioni', tipo: 'textarea', obbligatorio: false },
  ] as Campo[],
  testoModulo: 'Dicci che terreno vuoi vendere e dove: ti ricontattiamo per una valutazione gratuita e riservata.',
}

export const URL_SITO = `https://${SITO_CONFIG.dominio}`
