import type { Metadata } from 'next'
import Link from 'next/link'
import Cornice from '@/components/Cornice'
import CalcoloImposte from '@/components/CalcoloImposte'
import { descrizione, titolo } from '@/lib/seo'

export const metadata: Metadata = {
  title: titolo('Calcolo delle imposte sull’acquisto di un terreno agricolo'),
  description: descrizione('Calcola le imposte di chi compra un terreno agricolo: registro al 15% o al 9%, oppure piccola proprietà contadina con imposte fisse e catastale all’1%.'),
  alternates: { canonical: '/calcolo-imposte-terreno' },
}

const FAQ = [
  ['Quanto si paga di tasse per comprare un terreno agricolo?', 'Chi non è coltivatore diretto né IAP paga l’imposta di registro al 15%; coltivatori diretti e IAP senza agevolazione il 9%; con la piccola proprietà contadina registro e ipotecaria sono fisse e la catastale è all’1%.'],
  ['Chi può avere la piccola proprietà contadina?', 'Coltivatori diretti e IAP iscritti alla previdenza agricola, e le persone fisiche sotto i 40 anni che si impegnano a iscriversi entro 24 mesi (Testo unico dell’imposta di registro, art. 173).'],
  ['Le imposte le paga chi vende?', 'Di regola le imposte sull’atto le paga chi compra. Chi vende paga eventualmente le tasse sulla plusvalenza.'],
]

export default function Page() {
  const jsonld = { '@context': 'https://schema.org', '@type': 'FAQPage', mainEntity: FAQ.map(([d, r]) => ({ '@type': 'Question', name: d, acceptedAnswer: { '@type': 'Answer', text: r } })) }
  return (
    <Cornice>
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(jsonld) }} />
      <div className="testa-pagina">
        <div className="w">
          <div className="testa-pagina-pannello">
            <nav className="percorso" aria-label="Percorso">
              <Link href="/">Home</Link>
              <span>/</span>
              <span>Calcolo delle imposte</span>
            </nav>
            <h1>Calcolo delle imposte sull’acquisto di un terreno agricolo</h1>
            <p className="lead">Inserisci il prezzo e scegli chi compra: vedi subito quanto costano le imposte sull’atto. Serve anche a chi vende, per capire quanto può spendere il compratore.</p>
          </div>
        </div>
      </div>
      <section className="w elenco-sezione">
        <div className="calcolo-griglia">
          <div className="testa">
            <h2>Come funziona</h2>
            <p>
              Le imposte sull’atto dipendono da chi compra. Un coltivatore diretto con la piccola proprietà contadina paga pochissimo; un investitore paga il 15% di
              registro. Per questo, spesso, il compratore più forte per un terreno è un agricoltore.
            </p>
            <p>
              Regole e fonti sono nella guida alle <Link href="/guide/tasse-vendita-terreno-agricolo">tasse sulla vendita di un terreno</Link>; per le tasse di chi
              vende vedi la <Link href="/guide/plusvalenza-vendita-terreno">plusvalenza</Link>.
            </p>
          </div>
          <CalcoloImposte />
        </div>
        <div className="faq-lista" style={{ marginTop: 40 }}>
          {FAQ.map(([d, r]) => (
            <details key={d}>
              <summary>{d}</summary>
              <p>{r}</p>
            </details>
          ))}
        </div>
      </section>
    </Cornice>
  )
}
