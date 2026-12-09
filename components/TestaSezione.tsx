import Link from 'next/link'
import Foto, { FOTO, type NomeFoto } from './Foto'

// Intestazione delle pagine del menu: percorso, titolo, testo e una fotografia del territorio.
export default function TestaSezione({ titolo, lead, foto, percorso, posizione, children }: { titolo: string; lead: string; foto: NomeFoto; percorso: string; posizione?: string; children?: React.ReactNode }) {
  return (
    <div className="testa-sezione">
      <div className="w testa-sezione-griglia">
        <div className="testa-sezione-testo">
          <nav className="percorso" aria-label="Percorso">
            <Link href="/">Home</Link>
            <span>/</span>
            <span>{percorso}</span>
          </nav>
          <h1>{titolo}</h1>
          <p className="lead">{lead}</p>
          {children}
        </div>
        <figure className="testa-sezione-foto">
          <Foto n={foto} prima sizes="(max-width: 880px) 100vw, 40vw" posizione={posizione} />
          <figcaption>{FOTO[foto].luogo}</figcaption>
        </figure>
      </div>
    </div>
  )
}
