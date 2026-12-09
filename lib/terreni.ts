// Dati letti dai contenuti (regioni CREA, province dell'Agenzia delle Entrate) per le pagine principali.
import { tutti, type Contenuto } from './contenuti'

const dato = (c: Contenuto, chiave: string) => c.dati.find(([k]) => k.toLowerCase().startsWith(chiave.toLowerCase()))?.[1]
const numero = (s?: string) => (s ? Number(s.replace(/[^\d,-]/g, '').replace(',', '.')) || 0 : 0)

export type RigaRegione = { url: string; nome: string; valore: string; euro: number; variazione: string }

// Valore medio per ettaro 2024 (CREA) di ogni regione, come scritto nella sua pagina.
export function regioniValori(): RigaRegione[] {
  return tutti('regione').map((r) => {
    const v = dato(r, 'Valore medio') ?? ''
    return {
      url: r.url,
      nome: r.luogo ?? r.titolo,
      valore: v.replace(/\s*per ettaro/, ''),
      euro: numero(v.replace(/\s*€.*/, '').replace(/\./g, '')),
      variazione: dato(r, 'Variazione') ?? '',
    }
  })
}

// Regione amministrativa di ogni provincia presente nei valori agricoli medi.
const REGIONE_DI: Record<string, string> = {
  Alessandria: 'Piemonte', Asti: 'Piemonte', Biella: 'Piemonte', Cuneo: 'Piemonte', Novara: 'Piemonte', Torino: 'Piemonte', 'Verbano-Cusio-Ossola': 'Piemonte', Vercelli: 'Piemonte',
  Aosta: 'Valle d’Aosta',
  Bergamo: 'Lombardia', Brescia: 'Lombardia', Como: 'Lombardia', Cremona: 'Lombardia', Lecco: 'Lombardia', Mantova: 'Lombardia', Pavia: 'Lombardia', Sondrio: 'Lombardia', Varese: 'Lombardia',
  Bolzano: 'Trentino-Alto Adige', Trento: 'Trentino-Alto Adige',
  Belluno: 'Veneto', Padova: 'Veneto', Rovigo: 'Veneto', Treviso: 'Veneto', Venezia: 'Veneto', Verona: 'Veneto', Vicenza: 'Veneto',
  Gorizia: 'Friuli-Venezia Giulia', Pordenone: 'Friuli-Venezia Giulia', Trieste: 'Friuli-Venezia Giulia', Udine: 'Friuli-Venezia Giulia',
  Genova: 'Liguria', 'La Spezia': 'Liguria', Savona: 'Liguria', Imperia: 'Liguria',
  Bologna: 'Emilia-Romagna', Ferrara: 'Emilia-Romagna', 'Forlì-Cesena': 'Emilia-Romagna', Modena: 'Emilia-Romagna', Parma: 'Emilia-Romagna', Piacenza: 'Emilia-Romagna', Ravenna: 'Emilia-Romagna', 'Reggio Emilia': 'Emilia-Romagna', Rimini: 'Emilia-Romagna',
  Arezzo: 'Toscana', Firenze: 'Toscana', Livorno: 'Toscana', Lucca: 'Toscana', 'Massa-Carrara': 'Toscana', Pisa: 'Toscana', Siena: 'Toscana', Grosseto: 'Toscana', Pistoia: 'Toscana', Prato: 'Toscana',
  Perugia: 'Umbria', Terni: 'Umbria',
  Ancona: 'Marche', 'Ascoli Piceno': 'Marche', Macerata: 'Marche', 'Pesaro e Urbino': 'Marche', Fermo: 'Marche',
  Frosinone: 'Lazio', Latina: 'Lazio', Rieti: 'Lazio', Roma: 'Lazio', Viterbo: 'Lazio',
  Chieti: 'Abruzzo', 'L’Aquila': 'Abruzzo', Pescara: 'Abruzzo', Teramo: 'Abruzzo',
  Benevento: 'Campania', Napoli: 'Campania', Avellino: 'Campania', Caserta: 'Campania', Salerno: 'Campania',
  Foggia: 'Puglia', Bari: 'Puglia', Lecce: 'Puglia', Taranto: 'Puglia', Brindisi: 'Puglia',
  'Reggio Calabria': 'Calabria', Cosenza: 'Calabria', Catanzaro: 'Calabria',
  Catania: 'Sicilia', Siracusa: 'Sicilia', Palermo: 'Sicilia', Messina: 'Sicilia',
}

export type RigaProvincia = { url: string; nome: string; regioneAgrarie: string; seminativo: string; annualita: string }

export function provincePerRegione(): { regione: string; province: RigaProvincia[] }[] {
  const gruppi = new Map<string, RigaProvincia[]>()
  for (const p of tutti('luogo')) {
    const nome = p.luogo ?? p.titolo
    const reg = REGIONE_DI[nome] ?? 'Altre province'
    const riga = {
      url: p.url,
      nome,
      regioneAgrarie: dato(p, 'Regioni agrarie') ?? '',
      seminativo: dato(p, 'Seminativo') ?? '',
      annualita: dato(p, 'Annualit') ?? '',
    }
    gruppi.set(reg, [...(gruppi.get(reg) ?? []), riga])
  }
  return [...gruppi.entries()]
    .sort(([a], [b]) => (a === 'Altre province' ? 1 : b === 'Altre province' ? -1 : a.localeCompare(b, 'it')))
    .map(([regione, province]) => ({ regione, province: province.sort((a, b) => a.nome.localeCompare(b.nome, 'it')) }))
}
