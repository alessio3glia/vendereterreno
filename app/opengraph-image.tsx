// Immagine di condivisione di questa pagina: titolo della pagina sul modello del sito (lib/og.tsx).
import { og } from '@/lib/og'

export { alt, size, contentType } from '@/lib/og'

export default async function Image() {
  return og('Vendere un terreno agricolo al giusto prezzo', 'Prezzi CREA, prelazione e tasse, con le fonti ufficiali')
}
