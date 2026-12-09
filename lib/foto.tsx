// Fotografie del sito, scaricate da Wikimedia Commons e servite da public/foto (960 e 1920 px).
// Sono paesaggi agricoli italiani qualsiasi: le didascalie non li presentano come terreni in vendita.
// Ogni foto usata è accreditata nel piè di pagina, come chiede la licenza.
export type Foto = { id: string; alt: string; autore: string; licenza: string; pagina: string; pos?: string }

export const FOTO = {
  siepi: {
    id: 'siepi',
    alt: 'Colline coltivate a campi, vigne e oliveti divisi da siepi e filari di cipressi, con un casale in primo piano',
    autore: 'Repuli',
    licenza: 'CC BY-SA 4.0',
    pagina: 'https://commons.wikimedia.org/wiki/File:Campi_delimitati_da_siepi.jpg',
    pos: '50% 60%',
  },
  langhe: {
    id: 'langhe',
    alt: 'Filari di vite sulle colline delle Langhe, in Piemonte',
    autore: 'Alessandra Cimatti',
    licenza: 'CC BY 2.0',
    pagina: 'https://commons.wikimedia.org/wiki/File:Vineyards_in_Langhe.jpg',
    pos: '35% 60%',
  },
  ostuni: {
    id: 'ostuni',
    alt: 'Ulivi secolari in un oliveto vicino a Ostuni, in Puglia',
    autore: 'Isiwal',
    licenza: 'CC BY-SA 4.0',
    pagina: 'https://commons.wikimedia.org/wiki/File:Ostuni_olive_grove_SS379-3339.jpg',
    pos: '30% 55%',
  },
  burano: {
    id: 'burano',
    alt: 'Un campo di grano maturo con un girasole isolato, in Maremma',
    autore: 'Nitticora Albina',
    licenza: 'CC BY-SA 3.0',
    pagina: 'https://commons.wikimedia.org/wiki/File:Campo_di_grano_oasi_lago_Burano.JPG',
    pos: '50% 60%',
  },
  rotoballe: {
    id: 'rotoballe',
    alt: 'Rotoballe di fieno su un campo appena falciato nella campagna fiorentina',
    autore: 'PROPOLI87',
    licenza: 'CC BY-SA 4.0',
    pagina: 'https://commons.wikimedia.org/wiki/File:Rotoballe_nella_campagna_fiorentina.jpg',
    pos: '55% 70%',
  },
  arato: {
    id: 'arato',
    alt: 'Un campo appena arato in Toscana, con le zolle di terra rossa e una fila di alberi',
    autore: 'Wolfgang Moroder',
    licenza: 'CC BY-SA 3.0',
    pagina: 'https://commons.wikimedia.org/wiki/File:Via_Francigena_Toscana_campo_arato_2021.jpg',
    pos: '50% 60%',
  },
  astratta: {
    id: 'astratta',
    alt: 'Le colline nude della Val d’Orcia dopo l’aratura, con un sentiero che sale',
    autore: 'Albarubescens',
    licenza: 'CC BY-SA 4.0',
    pagina: 'https://commons.wikimedia.org/wiki/File:Orcia_astratta.jpg',
    pos: '50% 50%',
  },
  stefano: {
    id: 'stefano',
    alt: 'Spighe d’avena selvatica davanti ai filari di un vigneto a Santo Stefano Belbo',
    autore: 'Phyrexian',
    licenza: 'CC BY-SA 4.0',
    pagina: 'https://commons.wikimedia.org/wiki/File:Santo_Stefano_1050.jpg',
    pos: '50% 50%',
  },
} satisfies Record<string, Foto>

export const src = (f: Foto) => `/foto/${f.id}-960.jpg`
export const srcSet = (f: Foto) => `/foto/${f.id}-960.jpg 960w, /foto/${f.id}-1920.jpg 1920w`

export function Crediti() {
  return (
    <p className="crediti">
      Foto da Wikimedia Commons:{' '}
      {Object.values(FOTO).map((f, i) => (
        <span key={f.id}>
          {i > 0 && ', '}
          <a href={f.pagina} rel="nofollow noopener" target="_blank">
            {f.autore}
          </a>{' '}
          ({f.licenza})
        </span>
      ))}
      .
    </p>
  )
}
