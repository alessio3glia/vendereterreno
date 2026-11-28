import type { MetadataRoute } from 'next'
import { SITO_CONFIG as C } from '@/sito.config'

// Manifest: nome, colori e icone quando il sito viene salvato sulla schermata home del telefono.
export default function manifest(): MetadataRoute.Manifest {
  return {
    name: 'Vendere Terreno',
    short_name: 'Vendere Terreno',
    description: C.descrizione,
    lang: 'it',
    start_url: '/',
    display: 'browser',
    background_color: '#ffffff',
    theme_color: '#7a4e25',
    icons: [
      { src: '/icon-192.png', sizes: '192x192', type: 'image/png' },
      { src: '/icon-512.png', sizes: '512x512', type: 'image/png' },
      { src: '/icon-maskable-512.png', sizes: '512x512', type: 'image/png', purpose: 'maskable' },
    ],
  }
}
