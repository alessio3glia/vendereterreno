// Immagine di condivisione della regione: titolo della pagina sul modello del sito (lib/og.tsx).
import { og } from '@/lib/og'
import { trova } from '@/lib/contenuti'

export { alt, size, contentType } from '@/lib/og'

export default async function Image({ params }: { params: Promise<{ slug: string }> }) {
  return og(trova('regione', (await params).slug)?.titolo ?? '', 'Vendere un terreno agricolo')
}
