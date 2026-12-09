import Link from 'next/link'
import { SITO_CONFIG as C } from '@/sito.config'
import { tutti } from '@/lib/contenuti'
import Icona from './Icona'
import Modulo from './Modulo'
import MenuMobile from './MenuMobile'
import { Crediti } from './Foto'

// La richiesta di valutazione: in fondo alle pagine e nella home.
export function Richiesta({ titolo }: { titolo?: string }) {
  const o = C.organizzazione
  return (
    <section className="richiesta" id="preventivo" aria-labelledby="richiesta-titolo">
      <div className="w richiesta-griglia">
        <div className="richiesta-testo">
          <h2 id="richiesta-titolo">{titolo ?? 'Chiedi una valutazione del tuo terreno'}</h2>
          <p className="richiesta-sotto">{C.testoModulo}</p>
          <ol className="richiesta-passi">
            {C.home.passi.map((p, i) => (
              <li key={p.titolo}>
                <span className="richiesta-n" aria-hidden="true">
                  {i + 1}
                </span>
                <div>
                  <b>{p.titolo}</b>
                  <span>{p.testo}</span>
                </div>
              </li>
            ))}
          </ol>
          {o.email && (
            <p className="richiesta-mail">
              <Icona n="messaggio" size={18} />
              <span>
                Preferisci scrivere? <a href={`mailto:${o.email}`}>{o.email}</a>
              </span>
            </p>
          )}
        </div>
        <div className="richiesta-foglio">
          <p className="foglio-testa">Scheda del terreno</p>
          <Modulo />
        </div>
      </div>
    </section>
  )
}

const VOCI = [
  { href: '/regioni', nome: 'Prezzi per regione' },
  { href: `/${C.luoghi.base}`, nome: 'Valori agricoli medi' },
  { href: '/guide', nome: 'Guide' },
  { href: '/calcolo-imposte-terreno', nome: 'Calcolo imposte' },
  { href: '/contatti', nome: 'Contatti' },
]

// Intestazione, piede e (se richiesto) la richiesta di valutazione in fondo alla pagina.
export default function Cornice({ html, children, modulo = true, titoloModulo }: { html?: string; children?: React.ReactNode; modulo?: boolean; titoloModulo?: string }) {
  const haLuoghi = tutti('luogo').length > 0
  const haArticoli = tutti('articolo').length > 0
  const o = C.organizzazione
  const voci = VOCI.filter((v) => haLuoghi || v.href !== `/${C.luoghi.base}`)
  return (
    <>
      <a href="#contenuto" className="skip">
        Vai al contenuto
      </a>
      <header className="testata">
        <div className="w testata-riga">
          <Link href="/" className="marchio" aria-label={`${C.nome}, pagina iniziale`}>
            <span className="marchio-segno">
              <Icona n="terreno" size={22} />
            </span>
            <span className="marchio-nome">{C.nome}</span>
          </Link>
          <nav aria-label="Menu principale" className="menu">
            {voci.map((v) => (
              <Link key={v.href} href={v.href}>
                {v.nome}
              </Link>
            ))}
          </nav>
          <a href="#preventivo" className="btn btn-pieno btn-piccolo testata-cta">
            <span className="solo-largo">Valutazione gratuita</span>
            <span className="solo-stretto">Valutazione</span>
          </a>
          <MenuMobile
            voci={[
              ...voci,
              { href: '/guide/come-vendere-un-terreno-agricolo', nome: 'Come vendere un terreno' },
              { href: '/guide/prelazione-agraria', nome: 'Prelazione agraria' },
              { href: '/guide/tasse-vendita-terreno-agricolo', nome: 'Tasse sulla vendita' },
            ]}
          />
        </div>
      </header>
      <main id="contenuto">
        {html && <div dangerouslySetInnerHTML={{ __html: html }} />}
        {children}
        {modulo && <Richiesta titolo={titoloModulo} />}
      </main>
      <footer className="piede">
        <div className="w">
          <div className="piede-griglia">
            <div className="piede-chi">
              <Link href="/" className="marchio">
                <span className="marchio-segno">
                  <Icona n="terreno" size={22} />
                </span>
                <span className="marchio-nome">{C.nome}</span>
              </Link>
              <p>{C.descrizione}</p>
            </div>
            <div>
              <h2 className="piede-h">Vendere</h2>
              <ul>
                <li>
                  <Link href="/guide/come-vendere-un-terreno-agricolo">Come vendere un terreno</Link>
                </li>
                <li>
                  <Link href="/guide/quanto-vale-un-terreno-agricolo">Quanto vale un terreno</Link>
                </li>
                <li>
                  <Link href="/guide/prelazione-agraria">Prelazione agraria</Link>
                </li>
                <li>
                  <Link href="/guide/tasse-vendita-terreno-agricolo">Tasse sulla vendita</Link>
                </li>
                {C.servizi.map((s) => (
                  <li key={s.slug}>
                    <Link href={`/${s.slug}`}>{s.nome}</Link>
                  </li>
                ))}
                {haArticoli && (
                  <li>
                    <Link href="/blog">Domande frequenti</Link>
                  </li>
                )}
              </ul>
            </div>
            <div>
              <h2 className="piede-h">Prezzi e dati</h2>
              <ul>
                {voci.slice(0, 4).map((v) => (
                  <li key={v.href}>
                    <Link href={v.href}>{v.nome}</Link>
                  </li>
                ))}
              </ul>
            </div>
            <div>
              <h2 className="piede-h">Contatti</h2>
              <ul>
                {o.email && (
                  <li>
                    <a href={`mailto:${o.email}`}>{o.email}</a>
                  </li>
                )}
                <li>{o.indirizzo}</li>
                <li>
                  <Link href="/contatti">Scrivici dal modulo</Link>
                </li>
              </ul>
            </div>
          </div>
          <div className="piede-legale">
            <span>
              {o.ragioneSociale}
              {o.piva && <>, P.IVA {o.piva}</>}
            </span>
            <span className="piede-link">
              <Link href="/privacy">Privacy</Link>
              <a href="/llms.txt">llms.txt</a>
            </span>
          </div>
          <Crediti />
        </div>
      </footer>
      <div className="barra-mobile">
        <span>Valutazione gratuita del terreno</span>
        <a href="#preventivo" className="btn btn-chiaro">
          Richiedi
        </a>
      </div>
    </>
  )
}
