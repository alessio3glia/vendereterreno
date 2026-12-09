// Una zolla di terreno in rilievo: il campo di grano in superficie, gli strati di terra sui lati,
// un picchetto di confine con la bandierina verde. Solo decorativa (aria-hidden).
// Galleggia piano e la bandierina si muove; con prefers-reduced-motion resta tutto fermo.
export default function Zolla({ size = 220 }: { size?: number }) {
  // solchi paralleli al lato sinistro-alto della faccia superiore
  const solchi = Array.from({ length: 9 }, (_, i) => {
    const t = (i + 1) / 10
    const x = 30 + 90 * t
    const y = 90 + 50 * t
    return `M${x.toFixed(1)} ${y.toFixed(1)} l90 -50`
  })
  const sassi = [
    [52, 150, 3.2], [78, 168, 2.4], [96, 186, 3], [64, 182, 2], [104, 160, 2.2],
    [140, 178, 2.6], [170, 168, 3.1], [190, 150, 2.2], [156, 196, 2], [182, 184, 2.6],
  ]
  return (
    <div className="zolla" style={{ width: size, height: size }} aria-hidden="true">
      <svg viewBox="0 0 240 250">
        <defs>
          <linearGradient id="z-cima" x1="0" y1="0" x2="1" y2="1">
            <stop offset="0" stopColor="#f6e3a6" />
            <stop offset=".55" stopColor="#dfb85c" />
            <stop offset="1" stopColor="#b98a35" />
          </linearGradient>
          <linearGradient id="z-sx" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0" stopColor="#8a5a2e" />
            <stop offset="1" stopColor="#5e3c1e" />
          </linearGradient>
          <linearGradient id="z-dx" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0" stopColor="#6a4424" />
            <stop offset="1" stopColor="#3f2913" />
          </linearGradient>
          <radialGradient id="z-ombra" cx="50%" cy="50%" r="50%">
            <stop offset="0" stopColor="#000" stopOpacity=".45" />
            <stop offset="1" stopColor="#000" stopOpacity="0" />
          </radialGradient>
          <linearGradient id="z-luce" x1="0" y1="0" x2="1" y2="0">
            <stop offset="0" stopColor="#fff" stopOpacity=".5" />
            <stop offset="1" stopColor="#fff" stopOpacity="0" />
          </linearGradient>
        </defs>
        <ellipse className="zolla-ombra" cx="120" cy="232" rx="92" ry="12" fill="url(#z-ombra)" />
        <g className="zolla-blocco">
          {/* lato sinistro, in luce: strati di terra */}
          <path d="M30 90 L120 140 L120 220 L30 170 Z" fill="url(#z-sx)" />
          <path d="M30 108 L120 158 L120 162 L30 112 Z" fill="#a8743f" opacity=".55" />
          <path d="M30 140 L120 190 L120 220 L30 170 Z" fill="#b38654" opacity=".35" />
          {/* lato destro, in ombra */}
          <path d="M120 140 L210 90 L210 170 L120 220 Z" fill="url(#z-dx)" />
          <path d="M120 158 L210 108 L210 112 L120 162 Z" fill="#8a5a2e" opacity=".6" />
          <path d="M120 190 L210 140 L210 170 L120 220 Z" fill="#7a5430" opacity=".45" />
          {sassi.map(([x, y, r], i) => (
            <ellipse key={i} cx={x} cy={y} rx={r} ry={r * 0.7} fill={x < 120 ? '#d9c3a0' : '#a88d68'} opacity=".7" />
          ))}
          {/* radici sotto l'erba */}
          <path d="M60 106 q4 10 -2 18 M90 122 q-5 9 2 17 M150 124 q5 8 -1 16 M182 108 q-4 9 3 15" stroke="#e8d3ad" strokeOpacity=".35" strokeWidth="1.2" fill="none" strokeLinecap="round" />
          {/* superficie: campo di grano a solchi */}
          <path d="M120 40 L210 90 L120 140 L30 90 Z" fill="url(#z-cima)" />
          <g stroke="#a87a2c" strokeOpacity=".5" strokeWidth="1.3" strokeLinecap="round">
            {solchi.map((d) => (
              <path key={d} d={d} />
            ))}
          </g>
          {/* spigoli in luce */}
          <path d="M30 90 L120 40 L210 90" stroke="url(#z-luce)" strokeWidth="2" fill="none" strokeLinejoin="round" />
          <path d="M30 90 L120 140 L210 90" stroke="#fff3cf" strokeOpacity=".55" strokeWidth="1.4" fill="none" strokeLinejoin="round" />
          <path d="M120 140 V220" stroke="#000" strokeOpacity=".15" strokeWidth="1" />
          {/* germoglio */}
          <g transform="translate(84 92)">
            <path d="M0 0 V-12" stroke="#4d7f2f" strokeWidth="2" strokeLinecap="round" />
            <path d="M0 -6 C-6 -6.5 -9 -10 -9 -15 C-3.5 -14.5 0 -11 0 -6 Z" fill="#6fae46" />
            <path d="M0 -9 C5.5 -9.5 8.5 -13 8.5 -18 C3 -17.5 0 -14 0 -9 Z" fill="#5f9e3c" />
          </g>
          {/* picchetto di confine */}
          <g transform="translate(166 96)">
            <ellipse cx="0" cy="2" rx="6" ry="2.6" fill="#000" opacity=".25" />
            <path d="M-3 2 L-3 -52 L3 -55 L3 0 Z" fill="#f3e6cc" />
            <path d="M3 0 L3 -55 L5.5 -53.5 L5.5 1.5 Z" fill="#c9ad7d" />
            <path d="M-3 -20 L3 -23 L3 -17 L-3 -14 Z" fill="#c94e2a" />
            <g className="zolla-bandiera">
              <path d="M3 -54 C14 -58 20 -50 32 -54 L32 -38 C20 -34 14 -42 3 -38 Z" fill="var(--c-segnale)" />
              <path d="M3 -54 C14 -58 20 -50 32 -54 L32 -50 C20 -46 14 -54 3 -50 Z" fill="#fff" opacity=".25" />
            </g>
          </g>
        </g>
      </svg>
    </div>
  )
}
