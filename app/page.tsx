import Link from "next/link";
import Cornice, { Richiesta } from "@/components/Cornice";
import Foto, { FOTO, type NomeFoto } from "@/components/Foto";
import { SITO_CONFIG as C } from "@/sito.config";
import { ld, trova, tutti } from "@/lib/contenuti";
import { accorcia } from "@/lib/html";
import { regioniValori } from "@/lib/terreni";

export const metadata = { alternates: { canonical: "/" } };
export const revalidate = 3600;

// Il percorso di una vendita, nell'ordine in cui si affronta.
const PERCORSO: { nome: string; riga: string; href: string }[] = [
  { nome: "Quanto vale", riga: "Valori per ettaro del CREA per zona e coltura, poi le correzioni per acqua, accesso e forma.", href: "/guide/quanto-vale-un-terreno-agricolo" },
  { nome: "Documenti", riga: "Provenienza, visura, mappa catastale, contratti d’affitto, eredità.", href: "/guide/documenti-per-vendere-un-terreno" },
  { nome: "Certificato urbanistico", riga: "Lo rilascia il Comune e va allegato all’atto, altrimenti è nullo.", href: "/guide/certificato-di-destinazione-urbanistica" },
  { nome: "Prelazione agraria", riga: "Affittuario o confinante coltivatore: 30 giorni per comprare al tuo posto.", href: "/guide/prelazione-agraria" },
  { nome: "Notifica", riga: "Raccomandata con il preliminare firmato: senza, resta aperto il riscatto.", href: "/guide/notifica-della-prelazione-agraria" },
  { nome: "Tasse", riga: "Chi compra paga il registro; tu la plusvalenza solo in alcuni casi.", href: "/guide/tasse-vendita-terreno-agricolo" },
];

const COLTURE: { nome: string; foto: NomeFoto; guida: string; posizione?: string }[] = [
  { nome: "Vigneti", foto: "langhe", guida: "vendere-un-vigneto" },
  { nome: "Uliveti", foto: "ulivi", guida: "vendere-un-oliveto" },
  { nome: "Seminativi", foto: "piemonte", guida: "valore-seminativo-irriguo-per-ettaro", posizione: "50% 70%" },
  { nome: "Boschi", foto: "castagni", guida: "vendere-un-bosco", posizione: "60% 50%" },
];
const ALTRE_COLTURE = ["quanto-vale-un-ettaro-di-noccioleto", "quanto-vale-un-ettaro-di-agrumeto", "quanto-vale-un-ettaro-di-risaia", "prezzo-terreno-con-serre", "vendere-un-rudere-o-casale", "vendere-un-terreno-edificabile"];

const CASI: { titolo: string; guide: string[] }[] = [
  { titolo: "Eredità e comproprietà", guide: ["vendere-un-terreno-ereditato", "documenti-vendita-terreno-ereditato", "vendere-un-terreno-in-comproprieta"] },
  { titolo: "Usucapione", guide: ["usucapione-terreno-agricolo", "usucapione-terreno-agricolo-5-anni", "vendere-terreno-usucapito", "costi-usucapione-terreno"] },
  { titolo: "Titoli PAC", guide: ["titoli-pac-cosa-sono", "titoli-pac-e-vendita-del-terreno", "vendere-o-affittare-titoli-pac"] },
  { titolo: "Affitto e prelazione", guide: ["vendere-un-terreno-affittato", "affittare-o-vendere-un-terreno-agricolo", "riscatto-agrario"] },
  { titolo: "Vincoli e pesi", guide: ["servitu-di-passaggio-terreno", "terreno-con-uso-civico", "vendere-un-terreno-con-ipoteca", "esproprio-di-un-terreno-agricolo"] },
  { titolo: "Tasse di chi vende", guide: ["plusvalenza-vendita-terreno", "rivalutazione-del-valore-del-terreno"] },
];

const MEDIE: [string, string][] = [["Nord-Est", "47.100 €"], ["Nord-Ovest", "35.200 €"], ["Centro", "15.100 €"], ["Meridione", "13.300 €"], ["Isole", "8.600 €"]];

const FAQ = [
  { d: "Quanto vale un ettaro di terreno agricolo in Italia?", r: "Secondo il CREA, nel 2024 in media circa 22.400 euro, con forti differenze: 47.100 nel Nord-Est, 35.200 nel Nord-Ovest, 15.100 al Centro, 13.300 nel Meridione, 8.600 nelle Isole." },
  { d: "Chi ha diritto di prelazione su un terreno agricolo?", r: "L’affittuario coltivatore del fondo da almeno due anni e, se il terreno non è affittato, il confinante coltivatore diretto o imprenditore agricolo professionale." },
  { d: "Quali documenti servono per vendere un terreno?", r: "Titolo di provenienza, visura ed estratto di mappa catastale, certificato di destinazione urbanistica del Comune, eventuale contratto d’affitto." },
  { d: "Si pagano tasse quando si vende un terreno agricolo?", r: "Le imposte sull’atto le paga di regola chi compra. Chi vende paga sulla plusvalenza solo se il terreno non edificabile è stato comprato da cinque anni o meno; i terreni edificabili sono sempre tassati." },
];

export default function Home() {
  const regioni = regioniValori();
  const nProvince = tutti("luogo").length;
  const faqLd = ld({ "@context": "https://schema.org", "@type": "FAQPage", mainEntity: FAQ.map((f) => ({ "@type": "Question", name: f.d, acceptedAnswer: { "@type": "Answer", text: f.r } })) });
  const guida = (slug: string) => trova("guida", slug);
  return (
    <Cornice modulo={false}>
      <div dangerouslySetInnerHTML={{ __html: faqLd }} />

      <section className="hero">
        <div className="w hero-griglia">
          <div className="hero-testo">
            <h1>Vendere un terreno agricolo, al giusto prezzo.</h1>
            <p className="hero-sotto">{C.sottotitolo}</p>
            <div className="azioni">
              <a href="#preventivo" className="btn btn-pieno">
                Chiedi una valutazione gratuita
              </a>
              <Link href="/regioni" className="link-forte">
                Prezzi della tua regione
              </Link>
            </div>
            <p className="hero-nota">Dati CREA e Agenzia delle Entrate, norme citate pagina per pagina. Aggiornato a novembre 2026.</p>
          </div>
          <figure className="hero-foto">
            <Foto n="orcia" prima sizes="(max-width: 880px) 100vw, 44vw" />
            <figcaption>{FOTO.orcia.luogo}</figcaption>
            <div className="cartiglio" aria-label="Valore medio di un ettaro agricolo per area, CREA 2024">
              <p className="cartiglio-titolo">Un ettaro agricolo, in media</p>
              <dl>
                {MEDIE.map(([a, v]) => (
                  <div key={a}>
                    <dt>{a}</dt>
                    <dd>{v}</dd>
                  </div>
                ))}
                <div className="cartiglio-tot">
                  <dt>Italia</dt>
                  <dd>22.400 €</dd>
                </div>
              </dl>
              <p className="cartiglio-fonte">
                Fonte: CREA, mercato fondiario 2024. <Link href="/guide/quanto-vale-un-terreno-agricolo">Come si stima</Link>
              </p>
            </div>
          </figure>
        </div>
      </section>

      <section className="sezione percorso-sez" id="percorso" aria-labelledby="percorso-titolo">
        <div className="w percorso-griglia">
          <div className="percorso-lato">
            <h2 id="percorso-titolo">Dalla stima al rogito</h2>
            <p>Un terreno agricolo non si vende come una casa: c’è chi ha diritto di comprare per primo, e un certificato del Comune senza cui l’atto non vale.</p>
            <figure className="foto-mappa">
              <Foto n="mappa" sizes="(max-width: 880px) 100vw, 34vw" posizione="50% 40%" />
              <figcaption>{FOTO.mappa.luogo}</figcaption>
            </figure>
          </div>
          <ol className="percorso-lista">
            {PERCORSO.map((x, i) => (
              <li key={x.nome}>
                <span className="percorso-n" aria-hidden="true">
                  {i + 1}
                </span>
                <div>
                  <h3>
                    <Link href={x.href}>{x.nome}</Link>
                  </h3>
                  <p>{x.riga}</p>
                </div>
              </li>
            ))}
          </ol>
        </div>
      </section>

      <section className="sezione colture-sez" id="colture" aria-labelledby="colture-titolo">
        <div className="w">
          <div className="testa">
            <h2 id="colture-titolo">Ogni coltura ha il suo prezzo</h2>
            <p>Un vigneto a denominazione, un uliveto secolare, un seminativo irriguo e un bosco ceduo non si stimano allo stesso modo. Le guide spiegano cosa conta per ciascuno.</p>
          </div>
          <div className="appezzamenti">
            {COLTURE.map((c, i) => {
              const g = guida(c.guida);
              return (
                <Link href={g?.url ?? "/guide"} className={`appezzamento app-${i + 1}`} key={c.nome}>
                  <Foto n={c.foto} sizes="(max-width: 700px) 100vw, 50vw" posizione={c.posizione} />
                  <span className="appezzamento-testo">
                    <b>{c.nome}</b>
                    {g && <span>{accorcia(g.descrizione, 110)}</span>}
                  </span>
                </Link>
              );
            })}
          </div>
          <p className="altre-colture">
            E poi:{" "}
            {ALTRE_COLTURE.map(guida)
              .filter((g) => !!g)
              .map((g, i, a) => (
                <span key={g!.url}>
                  <Link href={g!.url}>{(g!.breve ?? g!.titolo).toLowerCase()}</Link>
                  {i < a.length - 1 ? ", " : "."}
                </span>
              ))}
          </p>
        </div>
      </section>

      <section className="sezione registro-sez" id="regioni" aria-labelledby="regioni-titolo">
        <div className="w">
          <div className="testa testa-larga">
            <h2 id="regioni-titolo">Quanto vale un ettaro, regione per regione</h2>
            <p>
              Valore medio 2024 secondo il CREA. Ogni pagina ha i valori per montagna, collina e pianura e le quotazioni per coltura. Per il dettaglio comunale ci sono i{" "}
              <Link href="/valori-agricoli-medi">valori agricoli medi di {nProvince} province</Link>.
            </p>
          </div>
          <ul className="registro">
            {regioni.map((r) => (
              <li key={r.url}>
                <Link href={r.url}>
                  <span className="registro-nome">{r.nome}</span>
                  <span className="registro-punti" aria-hidden="true" />
                  <span className="registro-valore">{r.valore}</span>
                </Link>
              </li>
            ))}
          </ul>
          <p className="registro-nota">Euro per ettaro di superficie agricola utilizzata. Fonte: CREA, Indagine sul mercato fondiario, rapporto 2024.</p>
        </div>
      </section>

      <section className="sezione casi-sez" id="guide" aria-labelledby="casi-titolo">
        <div className="w">
          <div className="testa">
            <h2 id="casi-titolo">I casi che complicano una vendita</h2>
            <p>Terreni ereditati, usucapiti, affittati, con titoli PAC o con una servitù: per ognuno la regola che si applica e cosa chiede il notaio.</p>
          </div>
          <div className="casi">
            {CASI.map((c) => (
              <div className="caso" key={c.titolo}>
                <h3>{c.titolo}</h3>
                <ul>
                  {c.guide
                    .map(guida)
                    .filter((g) => !!g)
                    .map((g) => (
                      <li key={g!.url}>
                        <Link href={g!.url}>{g!.titolo.split(/[:?]/)[0]}</Link>
                      </li>
                    ))}
                </ul>
              </div>
            ))}
          </div>
          <p className="casi-tutte">
            <Link href="/guide" className="link-forte">
              Tutte le guide
            </Link>
          </p>
        </div>
      </section>

      <section className="sezione domande-sez" id="domande" aria-labelledby="domande-titolo">
        <div className="w faq-griglia">
          <h2 id="domande-titolo">Le domande di chi vende un terreno</h2>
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
