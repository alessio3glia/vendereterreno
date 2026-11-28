# Strumenti comuni ai generatori di vendereterreno.com: scrittura dei file Markdown e fonti.
import os, yaml
QUI = os.path.dirname(os.path.abspath(__file__))
CONTENT = os.path.join(QUI, '..', 'content')
OGGI = '2026-11-28'

def scrivi(cartella, slug, meta, corpo):
    os.makedirs(os.path.join(CONTENT, cartella), exist_ok=True)
    meta = dict(meta)
    meta.setdefault('pubblicato', OGGI)
    meta.setdefault('aggiornato', OGGI)
    fm = yaml.safe_dump(meta, allow_unicode=True, sort_keys=False, width=1000)
    with open(os.path.join(CONTENT, cartella, slug + '.md'), 'w') as f:
        f.write('---\n' + fm + '---\n\n' + corpo.strip() + '\n')

NT = 'https://www.normattiva.it/uri-res/N2Ls?urn:nir:'
F = {
    'l590': ('Legge 26 maggio 1965, n. 590, art. 8 (prelazione dell’affittuario coltivatore)', NT + 'stato:legge:1965-05-26;590~art8'),
    'l817': ('Legge 14 agosto 1971, n. 817, art. 7 (prelazione del confinante)', NT + 'stato:legge:1971-08-14;817~art7'),
    'l36_2024': ('Legge 15 marzo 2024, n. 36 (imprenditoria giovanile in agricoltura)', NT + 'stato:legge:2024-03-15;36'),
    'dlgs99': ('D.Lgs. 29 marzo 2004, n. 99 (imprenditore agricolo professionale)', NT + 'stato:decreto.legislativo:2004-03-29;99'),
    'dpr380': ('D.P.R. 6 giugno 2001, n. 380, art. 30 (certificato di destinazione urbanistica)', NT + 'stato:decreto.del.presidente.della.repubblica:2001-06-06;380~art30'),
    'dpr131': ('D.P.R. 26 aprile 1986, n. 131, Tariffa parte prima, art. 1 (imposta di registro)', NT + 'stato:decreto.del.presidente.della.repubblica:1986-04-26;131'),
    'tu_registro': ('D.Lgs. 1 agosto 2025, n. 123, Testo unico dell’imposta di registro, art. 173 (piccola proprietà contadina)', 'https://miolegale.it/testi-unici/imposta-registro/art-173/'),
    'l25_2010': ('D.L. 194/2009, art. 2, comma 4-bis, conv. L. 25/2010 (piccola proprietà contadina)', NT + 'stato:decreto.legge:2009-12-30;194~art2'),
    'tuir67': ('D.P.R. 917/1986 (TUIR), art. 67, comma 1, lett. b (plusvalenze immobiliari)', NT + 'stato:decreto.del.presidente.della.repubblica:1986-12-22;917~art67'),
    'l266': ('Legge 23 dicembre 2005, n. 266, art. 1, comma 496 (imposta sostitutiva sulle plusvalenze)', NT + 'stato:legge:2005-12-23;266'),
    'cc732': ('Codice civile, art. 732 (prelazione del coerede)', NT + 'stato:regio.decreto:1942-03-16;262~art732'),
    'cc1100': ('Codice civile, artt. 1100 e seguenti (comunione)', NT + 'stato:regio.decreto:1942-03-16;262~art1100'),
    'cc2648': ('Codice civile, art. 2648 (trascrizione dell’accettazione di eredità)', NT + 'stato:regio.decreto:1942-03-16;262~art2648'),
    'l203': ('Legge 3 maggio 1982, n. 203 (contratti agrari)', NT + 'stato:legge:1982-05-03;203'),
    'l39': ('Legge 3 febbraio 1989, n. 39 (mediatori)', NT + 'stato:legge:1989-02-03;39'),
    'dlgs42': ('D.Lgs. 22 gennaio 2004, n. 42, art. 142 (aree tutelate per legge, boschi)', NT + 'stato:decreto.legislativo:2004-01-22;42~art142'),
    'rd3267': ('R.D. 30 dicembre 1923, n. 3267 (vincolo idrogeologico)', NT + 'stato:regio.decreto:1923-12-30;3267'),
    'dlgs34': ('D.Lgs. 3 aprile 2018, n. 34 (Testo unico foreste e filiere forestali)', NT + 'stato:decreto.legislativo:2018-04-03;34'),
    'reg1308': ('Regolamento (UE) n. 1308/2013, artt. 61-72 (autorizzazioni per gli impianti viticoli)', 'https://eur-lex.europa.eu/legal-content/IT/TXT/?uri=CELEX:32013R1308'),
    'l160': ('Legge 27 dicembre 2019, n. 160, art. 1, comma 758 (IMU sui terreni agricoli)', NT + 'stato:legge:2019-12-27;160'),
    'crea': ('CREA, Indagine sul mercato fondiario in Italia, Rapporto 2024', 'https://www.crea.gov.it/documents/68457/0/CREA-PB+-+Rapporto+PR+2024.pdf/27ada155-40fc-c33e-316e-8079673c2743?t=1761913560930'),
    'crea_pag': ('CREA, pagina dell’Indagine sul mercato fondiario', 'https://www.crea.gov.it/web/politiche-e-bioeconomia/-/indagine-mercato-fondiario'),
    'ecnews_prel': ('EC News, L’esercizio della prelazione agraria', 'https://www.ecnews.it/fiscale/fisco-e-patrimonio/agevolazioni/esercizio-prelazione-agraria/'),
    'qf_prel': ('QuiFinanza, La prelazione agraria del confinante (26/09/2025)', 'https://quifinanza.it/economia/la-prelazione-agraria-del-confinante-uno-sguardo-alla-prassi/916398/'),
    'if_registro': ('Informazione Fiscale, imposta di registro per i terreni senza piccola proprietà contadina', 'https://www.informazionefiscale.it/imposta-di-registro-terreni-senza-agevolazione-piccola-proprieta-contadina'),
    'ade_vam': ('Agenzia delle Entrate, valori agricoli medi', 'https://www.agenziaentrate.gov.it/portale/schede/fabbricatiterreni/omi/banche-dati/valori-agricoli-medi'),
}

def fonti(*k):
    return [{'nome': F[x][0], 'url': F[x][1]} for x in k]
