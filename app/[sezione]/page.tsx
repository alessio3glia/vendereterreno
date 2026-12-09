import type { Metadata } from 'next'
import { notFound } from 'next/navigation'
import Cornice from '@/components/Cornice'
import { SITO_CONFIG as C } from '@/sito.config'
import { trova, tutti } from '@/lib/contenuti'
import Link from 'next/link'
import TestaSezione from '@/components/TestaSezione'
import { provincePerRegione } from '@/lib/terreni'
import { paginaServizio } from '@/lib/html'
import { descrizione, titolo } from '@/lib/seo'

export const revalidate = 3600
export const dynamicParams = false

// Primo livello dell'indirizzo: o l'elenco dei luoghi (/citta) o una pagina servizio (/<slug>).
export function generateStaticParams() {
  return [{ sezione: C.luoghi.base }, ...tutti('pagina').filter((p) => p.slug !== 'home').map((p) => ({ sezione: p.slug }))]
}

export async function generateMetadata({ params }: { params: Promise<{ sezione: string }> }): Promise<Metadata> {
  const { sezione } = await params
  if (sezione === C.luoghi.base) return { title: titolo(C.luoghi.titoloElenco), description: descrizione('Valori agricoli medi dell’Agenzia delle Entrate provincia per provincia: seminativo, vigneto, uliveto, prato e bosco in euro per ettaro, regione agraria per regione agraria.'), alternates: { canonical: `/${sezione}` } }
  const p = trova('pagina', sezione)
  return p ? { title: titolo(p.titolo), description: descrizione(p.descrizione), alternates: { canonical: p.url } } : {}
}

export default async function Page({ params }: { params: Promise<{ sezione: string }> }) {
  const { sezione } = await params
  if (sezione === C.luoghi.base) {
    const gruppi = provincePerRegione()
    if (!gruppi.length) notFound()
    const n = gruppi.reduce((s, g) => s + g.province.length, 0)
    return (
      <Cornice>
        <TestaSezione
          percorso={C.luoghi.titoloElenco}
          titolo={C.luoghi.titoloElenco}
          lead={`I valori agricoli medi dell’Agenzia delle Entrate per ${n} province: euro per ettaro di seminativo, vigneto, uliveto, prato e bosco, regione agraria per regione agraria, con i comuni di ciascuna.`}
          foto="mappa"
          posizione="50% 35%"
        />
        <section className="w sezione-pagina" aria-labelledby="prov-titolo">
          <div className="testa testa-larga">
            <h2 id="prov-titolo">Scegli la provincia</h2>
            <p>Accanto a ogni provincia: quante regioni agrarie ha e il valore mediano del seminativo. Sono valori fiscali, utili come base: il prezzo di mercato si stima con i dati CREA e le caratteristiche del terreno.</p>
          </div>
          <div className="province">
            {gruppi.map((g) => (
              <section className="province-gruppo" key={g.regione} aria-label={g.regione}>
                <h3>{g.regione}</h3>
                <ul>
                  {g.province.map((p) => (
                    <li key={p.url}>
                      <Link href={p.url}>
                        <span className="prov-nome">{p.nome}</span>
                        <span className="prov-dati">
                          {p.regioneAgrarie && <span>{p.regioneAgrarie === '1' ? '1 regione agraria' : `${p.regioneAgrarie} regioni agrarie`}</span>}
                          {p.seminativo && <span>seminativo {p.seminativo}</span>}
                        </span>
                      </Link>
                    </li>
                  ))}
                </ul>
              </section>
            ))}
          </div>
        </section>
      </Cornice>
    )
  }
  const p = trova('pagina', sezione)
  if (!p || p.slug === 'home') notFound()
  return <Cornice html={paginaServizio(p)} />
}
