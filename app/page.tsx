import Link from "next/link";
import Cornice, { Richiesta } from "@/components/Cornice";
import Icona from "@/components/Icona";
import { SITO_CONFIG as C } from "@/sito.config";
import { ld, tutti } from "@/lib/contenuti";

export const metadata = { alternates: { canonical: "/" } };
export const revalidate = 3600;

const PERCORSO: { nome: string; riga: string; ico: string; href: string }[] = [
  { nome: "Quanto vale", riga: "Valori per ettaro del CREA per zona e coltura, poi le correzioni per acqua, accesso e forma.", ico: "euro", href: "/guide/quanto-vale-un-terreno-agricolo" },
  { nome: "Documenti", riga: "Provenienza, visura, mappa catastale, contratti d’affitto, eredità.", ico: "documento", href: "/guide/documenti-per-vendere-un-terreno" },
  { nome: "Certificato urbanistico", riga: "Lo rilascia il Comune e va allegato all’atto, altrimenti è nullo.", ico: "timbro", href: "/guide/certificato-di-destinazione-urbanistica" },
  { nome: "Prelazione agraria", riga: "Affittuario o confinante coltivatore: 30 giorni per comprare al tuo posto.", ico: "utenti", href: "/guide/prelazione-agraria" },
  { nome: "Notifica", riga: "Raccomandata con il preliminare firmato: senza, resta aperto il riscatto.", ico: "messaggio", href: "/guide/notifica-della-prelazione-agraria" },
  { nome: "Tasse", riga: "Chi compra paga il registro; tu la plusvalenza solo in alcuni casi.", ico: "calendario", href: "/guide/tasse-vendita-terreno-agricolo" },
];

const FAQ = [
  { d: "Quanto vale un ettaro di terreno agricolo in Italia?", r: "Secondo il CREA, nel 2024 in media circa 22.400 euro, con forti differenze: 47.100 nel Nord-Est, 35.200 nel Nord-Ovest, 15.100 al Centro, 13.300 nel Meridione, 8.600 nelle Isole." },
  { d: "Chi ha diritto di prelazione su un terreno agricolo?", r: "L’affittuario coltivatore del fondo da almeno due anni e, se il terreno non è affittato, il confinante coltivatore diretto o imprenditore agricolo professionale." },
  { d: "Quali documenti servono per vendere un terreno?", r: "Titolo di provenienza, visura ed estratto di mappa catastale, certificato di destinazione urbanistica del Comune, eventuale contratto d’affitto." },
  { d: "Si pagano tasse quando si vende un terreno agricolo?", r: "Le imposte sull’atto le paga di regola chi compra. Chi vende paga sulla plusvalenza solo se il terreno non edificabile è stato comprato da cinque anni o meno; i terreni edificabili sono sempre tassati." },
];

export default function Home() {
  const regioni = tutti("regione");
  const guide = tutti("guida").filter((g) => !g.dati.some(([k]) => k === "Regione"));
  const faqLd = ld({ "@context": "https://schema.org", "@type": "FAQPage", mainEntity: FAQ.map((f) => ({ "@type": "Question", name: f.d, acceptedAnswer: { "@type": "Answer", text: f.r } })) });
  return (
    <Cornice modulo={false}>
      <div dangerouslySetInnerHTML={{ __html: faqLd }} />
      <section className="ap-apertura">
        <div className="w ap-griglia">
          <div className="ap-testo">
            <span className="occhiello">Valutazione gratuita e riservata</span>
            <h1>
              Vendere un terreno agricolo,
              <br />
              <span className="verde">al giusto prezzo.</span>
            </h1>
            <p className="sotto">{C.sottotitolo}</p>
            <div className="azioni">
              <a href="#preventivo" className="btn btn-pieno">
                Chiedi una valutazione <Icona n="freccia" size={18} />
              </a>
              <Link href="/regioni" className="btn btn-contorno">
                Prezzi della tua regione
              </Link>
            </div>
            <ul className="ap-fiducia">
              <li>
                <Icona n="documento" size={18} /> Dati CREA e norme citate
              </li>
              <li>
                <Icona n="calendario" size={18} /> Aggiornato a novembre 2026
              </li>
            </ul>
          </div>
          <div className="checklist" aria-label="Valore medio per ettaro, per area">
            <div className="checklist-testa">
              <b>Un ettaro, in media</b>
              <span>CREA 2024</span>
            </div>
            <ol className="passi-lista">
              {[["Nord-Est", "47.100 €"], ["Nord-Ovest", "35.200 €"], ["Centro", "15.100 €"], ["Meridione", "13.300 €"], ["Isole", "8.600 €"], ["Italia", "22.400 €"]].map(([a, v]) => (
                <li key={a}>
                  <Link href="/guide/quanto-vale-un-terreno-agricolo">
                    <span className="nome">{a}</span>
                    <span className="stati"><span className="tag tag-s">{v}</span></span>
                  </Link>
                </li>
              ))}
            </ol>
            <p className="checklist-nota">
              <Icona n="lampo" size={15} />
              <span>
                Vigneti, frutteti e terreni irrigui valgono molto di più: <Link href="/regioni">guarda la tua regione</Link>.
              </span>
            </p>
          </div>
        </div>
      </section>

      <section className="sezione" id="percorso">
        <div className="w">
          <div className="testa testa-split">
            <div>
              <span className="occhiello">Passo per passo</span>
              <h2>Dalla stima al rogito.</h2>
            </div>
            <p>Un terreno agricolo non si vende come una casa: c’è chi ha diritto di comprare per primo e un certificato del Comune senza cui l’atto non vale.</p>
          </div>
          <div className="ademp-griglia">
            {PERCORSO.map((x, i) => (
              <Link href={x.href} className="ademp rv" key={x.nome} style={{ ["--d" as string]: i % 4 }}>
                <span className="ademp-testa">
                  <span className="ico"><Icona n={x.ico} /></span>
                  <span className="ademp-num">{String(i + 1).padStart(2, "0")}</span>
                </span>
                <h3>{x.nome}</h3>
                <p>{x.riga}</p>
              </Link>
            ))}
          </div>
        </div>
      </section>

      <section className="sezione sezione-cielo" id="regioni">
        <div className="w">
          <div className="testa testa-split">
            <div>
              <span className="occhiello">Regione per regione</span>
              <h2>Quanto vale un ettaro dove si trova il tuo terreno.</h2>
            </div>
            <p>Per ogni regione i valori medi del CREA per montagna, collina e pianura, e le quotazioni per vigneti, oliveti, seminativi e frutteti.</p>
          </div>
          <p style={{ marginBottom: 14 }}>
            E i <Link href="/valori-agricoli-medi">valori agricoli medi di {tutti("luogo").length} province</Link>, regione agraria per regione agraria.
          </p>
          <div className="attivita-chip">
            {regioni.map((r) => (
              <Link href={r.url} key={r.url}>{r.luogo ?? r.titolo}</Link>
            ))}
          </div>
        </div>
      </section>

      <section className="sezione" id="guide">
        <div className="w">
          <div className="testa testa-split">
            <div>
              <span className="occhiello">Le guide</span>
              <h2>Ogni caso, con la sua regola.</h2>
            </div>
            <p>Terreno affittato, ereditato, in comproprietà, edificabile; vigneti, oliveti e boschi.</p>
          </div>
          <div className="pratiche-lista">
            {guide.map((g, i) => (
              <Link href={g.url} className="pratica-riga rv" key={g.url} style={{ ["--d" as string]: i % 5 }}>
                <span className="ico"><Icona n="documento" /></span>
                <span>
                  <b>{g.breve ?? g.titolo}</b>
                  <small>{g.titolo.split(":")[0]}</small>
                </span>
                <Icona n="freccia" size={16} />
              </Link>
            ))}
          </div>
        </div>
      </section>

      <section className="sezione sezione-cielo" id="domande">
        <div className="w faq-griglia">
          <div className="testa">
            <span className="occhiello">Domande frequenti</span>
            <h2>Le domande di chi vende un terreno.</h2>
          </div>
          <div className="faq-lista">
            {FAQ.map((f) => (
              <details key={f.d}>
                <summary>{f.d}</summary>
                <p>{f.r}</p>
              </details>
            ))}
          </div>
        </div>
      </section>

      <Richiesta />
    </Cornice>
  );
}
