import type { Metadata } from 'next'
import Link from 'next/link'
import Cornice from '@/components/Cornice'
import TestaSezione from '@/components/TestaSezione'
import { regioniValori } from '@/lib/terreni'
import { descrizione, titolo } from '@/lib/seo'

export const revalidate = 3600

export const metadata: Metadata = {
  title: titolo('Prezzi dei terreni agricoli regione per regione (CREA 2024)'),
  description: descrizione('Quanto vale un ettaro di terreno agricolo in ogni regione italiana secondo il CREA: valori medi per zona altimetrica e quotazioni per coltura, con i passaggi per vendere.'),
  alternates: { canonical: '/regioni' },
}

export default function Page() {
  const righe = regioniValori()
  const ordinate = [...righe].sort((a, b) => b.euro - a.euro)
  const max = Math.max(...righe.map((r) => r.euro), 1)
  return (
    <Cornice>
      <TestaSezione
        percorso="Regioni"
        titolo="Vendere un terreno, regione per regione"
        lead="Il prezzo di un ettaro cambia moltissimo da una regione all’altra e da una coltura all’altra. Per ogni regione: i valori medi del CREA per zona e le quotazioni per coltura."
        foto="langhe"
      />
      <section className="w sezione-pagina" aria-labelledby="tab-titolo">
        <div className="testa testa-larga">
          <h2 id="tab-titolo">Valore medio di un ettaro nel 2024</h2>
          <p>Dalla regione più cara alla meno cara. La media italiana è 22.400 € per ettaro; apri una regione per i valori di montagna, collina e pianura e le quotazioni di vigneti, oliveti, seminativi e frutteti.</p>
        </div>
        <div className="tw">
          <table className="tab-regioni">
            <caption className="solo-lettori">Valore medio per ettaro dei terreni agricoli per regione, CREA 2024</caption>
            <thead>
              <tr>
                <th scope="col">Regione</th>
                <th scope="col" className="num">
                  Valore medio 2024
                </th>
                <th scope="col" className="barra-col">
                  <span className="solo-lettori">Confronto</span>
                </th>
                <th scope="col" className="num">
                  Sul 2023
                </th>
              </tr>
            </thead>
            <tbody>
              {ordinate.map((r) => (
                <tr key={r.url}>
                  <th scope="row">
                    <Link href={r.url}>{r.nome}</Link>
                  </th>
                  <td className="num">{r.valore}</td>
                  <td className="barra-col" aria-hidden="true">
                    <span className="barra-valore" style={{ width: `${Math.max(2, (r.euro / max) * 100)}%` }} />
                  </td>
                  <td className="num">{r.variazione}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
        <p className="registro-nota">Euro per ettaro di superficie agricola utilizzata. Fonte: CREA, Indagine sul mercato fondiario, rapporto 2024.</p>
      </section>
    </Cornice>
  )
}
