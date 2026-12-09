// Fotografie da Wikimedia Commons, con licenza libera verificata sulla pagina del file.
// Ogni foto usata nel sito è accreditata nel piè di pagina (CREDITI).
type Scheda = { file: string; hash: string; w: number; h: number; alt: string; autore: string; licenza: string; luogo: string }

export const FOTO = {
  orcia: {
    file: 'Prospettive_della_Val_d%E2%80%99Orcia.jpg',
    hash: '6/6c',
    w: 2279,
    h: 2848,
    alt: 'Campi di grano e un filare di cipressi in Val d’Orcia, alla prima luce del mattino',
    autore: 'Francesca Franchini',
    licenza: 'CC BY-SA 4.0',
    luogo: 'Val d’Orcia, Siena',
  },
  langhe: {
    file: 'Vineyards_in_Langhe.jpg',
    hash: 'b/be',
    w: 2816,
    h: 2112,
    alt: 'Filari di vigneto sulle colline delle Langhe, in Piemonte',
    autore: 'Alessandra Cimatti',
    licenza: 'CC BY 2.0',
    luogo: 'Langhe, Cuneo',
  },
  ulivi: {
    file: 'Puglia_-_Torre_Santa_Susanna_-_Contrada_Paradiso-_ulivi_giganti_secolari.jpg',
    hash: 'd/db',
    w: 5000,
    h: 3750,
    alt: 'Ulivi secolari dai tronchi contorti in un oliveto del Salento',
    autore: 'Deblu68',
    licenza: 'CC BY 3.0',
    luogo: 'Torre Santa Susanna, Brindisi',
  },
  piemonte: {
    file: 'Campagna_piemontese.jpg',
    hash: '4/44',
    w: 3088,
    h: 1744,
    alt: 'Campi arati e seminativi della campagna piemontese, con Asti e le Alpi innevate sullo sfondo',
    autore: 'Neq00',
    licenza: 'CC BY-SA 4.0',
    luogo: 'Campagna astigiana',
  },
  castagni: {
    file: 'Castagni.jpg',
    hash: 'a/ab',
    w: 4160,
    h: 3120,
    alt: 'Bosco di castagni con un grande tronco in primo piano, sul sentiero per Camaldoli',
    autore: 'Albarubescens',
    licenza: 'CC BY-SA 4.0',
    luogo: 'Casentino, Arezzo',
  },
  mappa: {
    file: 'Mappa_del_Catasto_Gregoriano_di_citta_della_pieve.jpg',
    hash: '6/68',
    w: 3072,
    h: 3840,
    alt: 'Foglio acquerellato del Catasto Gregoriano di Città della Pieve, con le particelle numerate',
    autore: 'Stato Pontificio, Catasto Gregoriano',
    licenza: 'pubblico dominio',
    luogo: 'Catasto Gregoriano, Città della Pieve (1820 circa)',
  },
} satisfies Record<string, Scheda>

export type NomeFoto = keyof typeof FOTO

const base = (f: Scheda) => `https://upload.wikimedia.org/wikipedia/commons/thumb/${f.hash}/${f.file}`
export const paginaFile = (f: Scheda) => `https://commons.wikimedia.org/wiki/File:${f.file}`

export default function Foto({
  n,
  sizes = '100vw',
  prima = false,
  className,
  posizione,
}: {
  n: NomeFoto
  sizes?: string
  prima?: boolean
  className?: string
  posizione?: string
}) {
  const f: Scheda = FOTO[n]
  const u = base(f)
  return (
    // eslint-disable-next-line @next/next/no-img-element
    <img
      className={className}
      src={`${u}/1280px-${f.file}`}
      srcSet={`${u}/960px-${f.file} 960w, ${u}/1280px-${f.file} 1280w, ${u}/1920px-${f.file} 1920w`}
      sizes={sizes}
      width={f.w}
      height={f.h}
      alt={f.alt}
      loading={prima ? 'eager' : 'lazy'}
      fetchPriority={prima ? 'high' : undefined}
      decoding="async"
      style={posizione ? { objectPosition: posizione } : undefined}
    />
  )
}

// Riga dei crediti fotografici per il piè di pagina.
export function Crediti() {
  const voci = Object.values(FOTO) as Scheda[]
  return (
    <p className="crediti">
      Fotografie da Wikimedia Commons:{' '}
      {voci.map((f, i) => (
        <span key={f.file}>
          <a href={paginaFile(f)} target="_blank" rel="noopener">
            {f.autore}
          </a>{' '}
          ({f.licenza}){i < voci.length - 1 ? ', ' : '.'}
        </span>
      ))}
    </p>
  )
}
