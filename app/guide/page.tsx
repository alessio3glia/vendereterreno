import { notFound } from 'next/navigation'
import Cornice from '@/components/Cornice'
import { SITO_CONFIG as C } from '@/sito.config'
import { tutti } from '@/lib/contenuti'
import { filtriBlog, paginaElenco } from '@/lib/html'
import { titolo } from '@/lib/seo'

export const revalidate = 3600
export const metadata = { title: titolo('Guide per vendere un terreno agricolo'), description: 'Prelazione agraria, certificato di destinazione urbanistica, imposte, plusvalenza, terreni ereditati, affittati e in comproprietà, vigneti, oliveti e boschi: le guide per vendere un terreno.', alternates: { canonical: '/guide' } }

export default function Page() {
  const voci = tutti('guida')
  if (!voci.length) notFound()
  return <Cornice html={paginaElenco({ eyb: C.nome, titolo: 'Guide complete', sotto: 'Tutto quello che serve sapere, passo per passo.', voci, filtri: filtriBlog('guide') })} />
}
