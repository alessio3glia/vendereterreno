'use client'
import { useState } from 'react'

const euro = (n: number) => Math.round(Math.max(0, n)).toString().replace(/\B(?=(\d{3})+(?!\d))/g, '.') + ' €'

// Imposte sull’atto per chi compra un terreno agricolo. Aliquote: Tariffa dell’imposta di registro (15% e 9%),
// piccola proprietà contadina (registro e ipotecaria fisse, catastale 1%). Importi fissi indicativi: da verificare con il notaio.
const CASI = [
  { id: 'altro', nome: 'Chi compra non è coltivatore diretto né IAP', registro: 0.15, nota: 'Registro al 15%, minimo 1.000 €; ipotecaria e catastale fisse.' },
  { id: 'cd', nome: 'Coltivatore diretto o IAP senza piccola proprietà contadina', registro: 0.09, nota: 'Registro al 9%, minimo 1.000 €; ipotecaria e catastale fisse.' },
  { id: 'ppc', nome: 'Piccola proprietà contadina (CD/IAP iscritti, o under 40 che si impegnano a iscriversi)', registro: 0, nota: 'Registro e ipotecaria in misura fissa, catastale all’1%.' },
]

export default function CalcoloImposte() {
  const [prezzo, setPrezzo] = useState('50000')
  const [caso, setCaso] = useState('altro')
  const p = Math.max(0, Number(String(prezzo).replace(/\./g, '').replace(',', '.')) || 0)
  const c = CASI.find((x) => x.id === caso)!
  const righe: [string, number][] =
    caso === 'ppc'
      ? [['Imposta di registro (fissa)', 200], ['Imposta ipotecaria (fissa)', 200], ['Imposta catastale (1%)', p * 0.01]]
      : [[`Imposta di registro (${c.registro * 100}%)`, Math.max(1000, p * c.registro)], ['Imposta ipotecaria (fissa)', 50], ['Imposta catastale (fissa)', 50]]
  const tot = righe.reduce((s, [, v]) => s + v, 0)
  return (
    <div className="calcolo">
      <div className="calcolo-testa">
        Imposte di chi compra un terreno agricolo <span>Stima</span>
      </div>
      <div className="stima">
        <label className="campo-sel">
          <span>Prezzo del terreno (€)</span>
          <input inputMode="decimal" value={prezzo} onChange={(e) => setPrezzo(e.target.value)} />
        </label>
        <label className="campo-sel">
          <span>Chi compra</span>
          <select value={caso} onChange={(e) => setCaso(e.target.value)}>
            {CASI.map((x) => (
              <option key={x.id} value={x.id}>{x.nome}</option>
            ))}
          </select>
          <small>{c.nota}</small>
        </label>
      </div>
      {righe.map(([n, v]) => (
        <div className="voce" key={n}>
          <div><b>{n}</b></div>
          <span />
          <span className="importo">{euro(v)}</span>
        </div>
      ))}
      <div className="totale">
        <div>
          <b>Totale imposte</b>
          <small>{p > 0 ? `${((tot / p) * 100).toFixed(1).replace('.', ',')}% del prezzo` : ''}</small>
        </div>
        <strong aria-live="polite">{euro(tot)}</strong>
      </div>
      <p className="calcolo-nota">
        Stima indicativa, senza onorario del notaio (ridotto della metà con la piccola proprietà contadina) né eventuali fabbricati. Il calcolo esatto lo fa il notaio,
        che applica le regole vigenti al momento dell’atto.
      </p>
    </div>
  )
}
