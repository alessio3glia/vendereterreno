import type { Metadata } from 'next'
import { notFound } from 'next/navigation'
import Cornice from '@/components/Cornice'
import { SITO_CONFIG as C } from '@/sito.config'
import { foglia, tutti } from '@/lib/contenuti'
import { paginaContenuto } from '@/lib/html'
import { descrizione, titolo } from '@/lib/seo'

export const revalidate = 3600
export const dynamicParams = false

// Regioni agrarie di una provincia: /valori-agricoli-medi/<provincia>/<regione-agraria>
export function generateStaticParams() {
  return tutti('foglia').map((f) => ({ sezione: C.luoghi.base, slug: f.madre!, foglia: f.slug }))
}

export async function generateMetadata({ params }: { params: Promise<{ slug: string; foglia: string }> }): Promise<Metadata> {
  const { slug, foglia: f } = await params
  const c = foglia(slug, f)
  return c ? { title: titolo(c.titolo), description: descrizione(c.descrizione), alternates: { canonical: c.url } } : {}
}

export default async function Page({ params }: { params: Promise<{ sezione: string; slug: string; foglia: string }> }) {
  const { sezione, slug, foglia: f } = await params
  const c = sezione === C.luoghi.base ? foglia(slug, f) : undefined
  if (!c) notFound()
  return <Cornice html={paginaContenuto(c)} titoloModulo={`Vendi un terreno ${c.breve ?? ''}? Valutazione gratuita`} />
}
