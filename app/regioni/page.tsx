import type { Metadata } from 'next'
import Cornice from '@/components/Cornice'
import { tutti } from '@/lib/contenuti'
import { paginaElenco } from '@/lib/html'
import { descrizione, titolo } from '@/lib/seo'

export const revalidate = 3600

export const metadata: Metadata = {
  title: titolo('Prezzi dei terreni agricoli regione per regione (CREA 2024)'),
  description: descrizione('Quanto vale un ettaro di terreno agricolo in ogni regione italiana secondo il CREA: valori medi per zona altimetrica e quotazioni per coltura, con i passaggi per vendere.'),
  alternates: { canonical: '/regioni' },
}

export default function Page() {
  return (
    <Cornice
      html={paginaElenco({
        eyb: 'Regioni',
        titolo: 'Vendere un terreno, regione per regione',
        sotto: 'Il prezzo di un ettaro cambia moltissimo da una regione all’altra e da una coltura all’altra. Per ogni regione: i valori medi del CREA per zona e le quotazioni per coltura.',
        voci: tutti('regione'),
        percorso: [{ nome: 'Regioni' }],
      })}
    />
  )
}
