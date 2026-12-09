import Link from 'next/link'
import { notFound } from 'next/navigation'
import Cornice from '@/components/Cornice'
import TestaSezione from '@/components/TestaSezione'
import { SITO_CONFIG as C } from '@/sito.config'
import { tutti, type Contenuto } from '@/lib/contenuti'
import { titolo } from '@/lib/seo'

export const revalidate = 3600
export const metadata = { title: titolo('Guide per vendere un terreno agricolo'), description: 'Prelazione agraria, certificato di destinazione urbanistica, imposte, plusvalenza, terreni ereditati, affittati e in comproprietà, vigneti, oliveti e boschi: le guide per vendere un terreno.', alternates: { canonical: '/guide' } }

// Le guide regionali per coltura ("Vendere un oliveto in Toscana") hanno la regione tra i dati.
const regioneDi = (g: Contenuto) => g.dati.find(([k]) => k === 'Regione')?.[1]
const ORDINE_TEMI = ['generale', 'prelazione', 'documenti', 'fisco', 'tipi']
const nomeBreve = (g: Contenuto) => g.titolo.split(/[:?]/)[0]

export default function Page() {
  const voci = tutti('guida')
  if (!voci.length) notFound()
  const generali = voci.filter((g) => !regioneDi(g))
  const regionali = voci.filter((g) => regioneDi(g))
  // Coltura dal titolo: "Vendere un oliveto in Toscana: ..." → "oliveto".
  const colture = new Map<string, Contenuto[]>()
  for (const g of regionali) {
    const m = nomeBreve(g).match(/^Vendere (?:un |una |il |la )?(.+?) (?:in|nel|nelle|nella) /i)
    const k = (m?.[1] ?? 'Altro').replace(/^./, (x) => x.toUpperCase())
    colture.set(k, [...(colture.get(k) ?? []), g])
  }
  return (
    <Cornice>
      <TestaSezione
        percorso="Guide"
        titolo="Le guide per vendere un terreno"
        lead="Tutto quello che serve sapere prima di mettere in vendita un terreno agricolo: valore, documenti, prelazione, tasse e i casi particolari, con le norme e le fonti ufficiali citate."
        foto="ulivi"
      >
        <p className="testa-sezione-link">
          Se parti da zero: <Link href="/guide/come-vendere-un-terreno-agricolo">come vendere un terreno agricolo, dalla valutazione al rogito</Link>.
        </p>
      </TestaSezione>
      <section className="w sezione-pagina" aria-label="Guide per argomento">
        <div className="temi-guide">
          {ORDINE_TEMI.filter((t) => C.temi[t]).map((t) => {
            const lista = generali.filter((g) => g.tema === t)
            if (!lista.length) return null
            return (
              <section className="tema-guide" key={t} aria-labelledby={`tema-${t}`}>
                <div className="tema-guide-testa">
                  <h2 id={`tema-${t}`}>{C.temi[t].nome}</h2>
                  <p>{C.temi[t].descrizione}</p>
                </div>
                <ul>
                  {lista.map((g) => (
                    <li key={g.url}>
                      <Link href={g.url}>{nomeBreve(g)}</Link>
                    </li>
                  ))}
                </ul>
              </section>
            )
          })}
        </div>
      </section>
      {colture.size > 0 && (
        <section className="w sezione-pagina colture-regioni" aria-labelledby="colture-reg">
          <div className="testa testa-larga">
            <h2 id="colture-reg">Coltura per coltura, regione per regione</h2>
            <p>Quotazioni CREA della coltura nella regione, regole locali e cosa controllare prima di vendere.</p>
          </div>
          <dl className="matrice">
            {[...colture.entries()].map(([k, lista]) => (
              <div key={k}>
                <dt>{k}</dt>
                <dd>
                  {lista
                    .sort((a, b) => (regioneDi(a) ?? '').localeCompare(regioneDi(b) ?? '', 'it'))
                    .map((g) => (
                      <Link key={g.url} href={g.url}>
                        {regioneDi(g)}
                      </Link>
                    ))}
                </dd>
              </div>
            ))}
          </dl>
        </section>
      )}
    </Cornice>
  )
}
