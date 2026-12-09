// Il marchio di Vendere Terreno: una collina di grano, il campo arato in primo piano con i solchi
// che vanno verso l'orizzonte e un germoglio verde in cima. Lo stesso disegno è in app/icon.svg.
export function Segno({ size = 38 }: { size?: number }) {
  return (
    <svg width={size} height={size} viewBox="0 0 48 48" aria-hidden="true" className="segno">
      <rect width="48" height="48" rx="13" fill="var(--c-blu)" />
      <path d="M0 29 C12 20 28 19 48 26 V35 A13 13 0 0 1 35 48 H13 A13 13 0 0 1 0 35 Z" fill="var(--c-acc)" />
      <path d="M0.4 37.5 C14 31 32 31 48 35.5 A13 13 0 0 1 35 48 H13 A13 13 0 0 1 0.4 37.5 Z" fill="#fff" />
      <path d="M11 47.6 L21.5 33.6 M22.5 48 L26 32.9 M34 48 L30.5 33 M44.5 41 L35 33.8" stroke="var(--c-blu)" strokeOpacity=".45" strokeWidth="1.6" strokeLinecap="round" />
      <path d="M24 22.5 V13.5" stroke="#fff" strokeWidth="1.8" strokeLinecap="round" />
      <path d="M24 17 C20.6 16.6 18.6 14.4 18.6 11 C22 11.4 24 13.6 24 17 Z M24 15 C27.4 14.6 29.4 12.4 29.4 9 C26 9.4 24 11.6 24 15 Z" fill="var(--c-segnale)" />
    </svg>
  )
}

export default function Marchio({ chiaro = false }: { chiaro?: boolean }) {
  return (
    <span className={`marchio-forma${chiaro ? ' chiaro' : ''}`}>
      <Segno />
      <span className="marchio-parole">
        <span className="m1">Vendere</span>
        <span className="m2">Terreno</span>
      </span>
    </span>
  )
}
