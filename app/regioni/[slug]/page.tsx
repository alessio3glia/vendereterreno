import type { Metadata } from 'next'
import { notFound } from 'next/navigation'
import Cornice from '@/components/Cornice'
import { trova, tutti } from '@/lib/contenuti'
import { paginaContenuto } from '@/lib/html'
import { descrizione, titolo } from '@/lib/seo'

export const revalidate = 3600
export const dynamicParams = false

// Una pagina per regione: /regioni/lazio
export function generateStaticParams() {
  return tutti('regione').map((r) => ({ slug: r.slug }))
}

export async function generateMetadata({ params }: { params: Promise<{ slug: string }> }): Promise<Metadata> {
  const { slug } = await params
  const r = trova('regione', slug)
  return r ? { title: titolo(r.titolo), description: descrizione(r.descrizione), alternates: { canonical: r.url } } : {}
}

export default async function Page({ params }: { params: Promise<{ slug: string }> }) {
  const { slug } = await params
  const r = trova('regione', slug)
  if (!r) notFound()
  return <Cornice html={paginaContenuto(r)} titoloModulo={`Vendi un terreno ${r.breve ?? ''}? Valutazione gratuita`} />
}
