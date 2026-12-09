import Cornice from '@/components/Cornice'
import TestaSezione from '@/components/TestaSezione'
import { SITO_CONFIG as C } from '@/sito.config'
import { descrizione, titolo } from '@/lib/seo'

export const metadata = { title: titolo('Chiedi un preventivo'), description: descrizione(C.testoModulo), alternates: { canonical: '/contatti' } }

export default function Page() {
  const o = C.organizzazione
  return (
    <Cornice titoloModulo="Scrivici del tuo terreno">
      <TestaSezione percorso="Contatti" titolo="Contatti" lead={`${C.testoModulo} La valutazione è gratuita e senza impegno.`} foto="piemonte" posizione="50% 65%">
        <dl className="recapiti">
          {o.email && (
            <div>
              <dt>Email</dt>
              <dd>
                <a href={`mailto:${o.email}`}>{o.email}</a>
              </dd>
            </div>
          )}
          <div>
            <dt>Sede</dt>
            <dd>{o.indirizzo}</dd>
          </div>
          <div>
            <dt>Società</dt>
            <dd>
              {o.ragioneSociale}
              {o.piva && `, P.IVA ${o.piva}`}
            </dd>
          </div>
        </dl>
      </TestaSezione>
    </Cornice>
  )
}
