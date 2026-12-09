import Link from "next/link";
import Cornice, { Richiesta } from "@/components/Cornice";
import Icona from "@/components/Icona";
import { SITO_CONFIG as C } from "@/sito.config";
import { ld, tutti } from "@/lib/contenuti";
import Zolla from "@/components/Zolla";
import { FOTO, src, srcSet } from "@/lib/foto";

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

// Le colture che valgono di più: testi presi dalle guide del sito.
const COLTURE = [
  { f: FOTO.langhe, t: "Vigneti", p: "Valgono molto più di un seminativo, soprattutto in zona DOC o DOCG.", href: "/guide/vendere-un-vigneto" },
  { f: FOTO.ostuni, t: "Oliveti", p: "Tra 10.000 e 30.000 euro per ettaro secondo le quotazioni regionali del CREA.", href: "/guide/vendere-un-oliveto" },
  { f: FOTO.burano, t: "Seminativi", p: "L’acqua può raddoppiare il valore di un seminativo.", href: "/guide/valore-seminativo-irriguo-per-ettaro" },
];

// I casi più frequenti, con la regola che li governa (dalle guide).
const CASI = [
  { f: FOTO.rotoballe, ico: "utenti", t: "Terreno affittato", p: "Il contratto continua con chi compra e l’affittuario coltivatore ha la prelazione.", href: "/guide/vendere-un-terreno-affittato" },
  { f: FOTO.astratta, ico: "documento", t: "Terreno ereditato", p: "Servono successione, voltura catastale e accettazione dell’eredità. Firmano tutti gli eredi.", href: "/guide/vendere-un-terreno-ereditato" },
  { f: FOTO.stefano, ico: "mappa", t: "In comproprietà", p: "Serve il consenso di tutti, ma ciascuno può vendere la propria quota.", href: "/guide/vendere-un-terreno-in-comproprieta" },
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
      <section className="ap-apertura ap-con-foto">
        <img className="ap-foto" data-parallax="0.1" src={src(FOTO.siepi)} srcSet={srcSet(FOTO.siepi)} sizes="100vw" alt="" fetchPriority="high" style={{ objectPosition: FOTO.siepi.pos }} />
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
          <div className="checklist checklist-vetro" data-tilt="6" aria-label="Valore medio per ettaro, per area">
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
              <Link href={x.href} className={`ademp rv${i === 0 ? " ademp-principale" : ""}`} key={x.nome} style={{ ["--d" as string]: i % 4 }}>
                <span className="ademp-testa">
                  <span className="ico"><Icona n={x.ico} /></span>
                  <span className="ademp-num">{String(i + 1).padStart(2, "0")}</span>
                </span>
                <h3>{x.nome}</h3>
                <p>{x.riga}</p>
              </Link>
            ))}
            <Link href="/calcolo-imposte-terreno" className="ademp ademp-extra rv" style={{ ["--d" as string]: 3 }}>
              <span className="ademp-testa">
                <span className="ico"><Icona n="euro" /></span>
              </span>
              <h3>Calcolo imposte</h3>
              <p>Registro al 15% o al 9%, o piccola proprietà contadina: quanto paga chi compra.</p>
            </Link>
          </div>
        </div>
      </section>

      <section className="colture" aria-labelledby="colture-titolo">
        <div className="w">
          <div className="testa testa-split">
            <div>
              <span className="occhiello">Che terreno vendi</span>
              <h2 id="colture-titolo">La coltura cambia il prezzo.</h2>
            </div>
            <p>Vigneti, frutteti e terreni irrigui valgono molto di più di un seminativo asciutto. Per ognuno, le quotazioni del CREA.</p>
          </div>
          <div className="colture-griglia">
            {COLTURE.map((c, i) => (
              <Link href={c.href} className="coltura-tile rv" data-tilt="7" key={c.t} style={{ ["--d" as string]: i }}>
                <img src={src(c.f)} srcSet={srcSet(c.f)} sizes="(max-width: 900px) 100vw, 480px" alt={c.f.alt} loading="lazy" style={{ objectPosition: c.f.pos }} />
                <span className="coltura-testo">
                  <b>{c.t}</b>
                  <span>{c.p}</span>
                  <span className="vai">Leggi la guida <Icona n="freccia" size={16} /></span>
                </span>
              </Link>
            ))}
          </div>
        </div>
      </section>

      <section className="nastro" aria-label="Le regioni con i valori del CREA">
        <div className="nastro-scorre">
          {[0, 1].map((k) => (
            <ul key={k} aria-hidden={k === 1 ? true : undefined}>
              {regioni.map((r) => (
                <li key={r.url}>
                  <Icona n="terreno" size={16} /> {r.luogo ?? r.titolo}
                </li>
              ))}
            </ul>
          ))}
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
          <div className="carte carte-3 casi">
            {CASI.map((c, i) => (
              <Link href={c.href} className="carta carta-foto rv" key={c.t} style={{ ["--d" as string]: i }}>
                <span className="carta-img">
                  <img src={src(c.f)} srcSet={srcSet(c.f)} sizes="(max-width: 700px) 100vw, 400px" alt={c.f.alt} loading="lazy" style={{ objectPosition: c.f.pos }} />
                  <span className="ico"><Icona n={c.ico} size={22} /></span>
                </span>
                <span className="carta-corpo">
                  <h3>{c.t}</h3>
                  <p>{c.p}</p>
                </span>
              </Link>
            ))}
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

      <Richiesta oggetto={<Zolla size={250} />} />
    </Cornice>
  );
}
