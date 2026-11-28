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
    'l207': ('Legge 30 dicembre 2024, n. 207, art. 1, comma 30 (rivalutazione a regime di terreni e partecipazioni)', NT + 'stato:legge:2024-12-30;207'),
    'fisco7': ('Fisco7, rivalutazione dei terreni a regime: perizia e versamento entro il 30 novembre (novembre 2025)', 'https://www.fisco7.it/2025/11/rivalutazione-aree-edificabile-a-regime-la-scadenza-del-1-dicembre/'),
    'l168': ('Legge 20 novembre 2017, n. 168, art. 3 (domini collettivi e usi civici)', NT + 'stato:legge:2017-11-20;168'),
    'l1766': ('Legge 16 giugno 1927, n. 1766 (riordinamento degli usi civici)', NT + 'stato:legge:1927-06-16;1766'),
    'dpr327': ('D.P.R. 8 giugno 2001, n. 327 (Testo unico sulle espropriazioni)', NT + 'stato:decreto.del.presidente.della.repubblica:2001-06-08;327'),
    'cost181': ('Corte costituzionale, sentenza n. 181 del 2011 (indennità di esproprio delle aree non edificabili)', 'https://www.cortecostituzionale.it/actionSchedaPronuncia.do?anno=2011&numero=181'),
    'tub40bis': ('D.Lgs. 1 settembre 1993, n. 385 (TUB), art. 40-bis (cancellazione delle ipoteche)', NT + 'stato:decreto.legislativo:1993-09-01;385~art40bis'),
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
    'cc1158': ('Codice civile, art. 1158 (usucapione dei beni immobili)', NT + 'stato:regio.decreto:1942-03-16;262~art1158'),
    'cc1159bis': ('Codice civile, art. 1159-bis (usucapione speciale per la piccola proprietà rurale)', NT + 'stato:regio.decreto:1942-03-16;262~art1159bis'),
    'l346': ('Legge 10 maggio 1976, n. 346 (procedura per l’usucapione speciale)', NT + 'stato:legge:1976-05-10;346'),
    'cc1051': ('Codice civile, art. 1051 (passaggio coattivo per il fondo intercluso)', NT + 'stato:regio.decreto:1942-03-16;262~art1051'),
    'cc1027': ('Codice civile, artt. 1027 e seguenti (servitù prediali)', NT + 'stato:regio.decreto:1942-03-16;262~art1027'),
    'dl63': ('D.L. 15 maggio 2024, n. 63, art. 5 (impianti fotovoltaici in aree agricole)', NT + 'stato:decreto.legge:2024-05-15;63~art5'),
    'ance_fv': ('ANCE, fotovoltaici a terra: limiti nelle zone agricole', 'https://ance.it/2024/05/fotovoltaici-a-terra-limiti-nelle-zone-agricole'),
    'ecnews_pac': ('EC News, Il trasferimento dei titoli PAC', 'https://www.ecnews.it/fiscale/fisco-e-patrimonio/imposte-sul-reddito/trasferimento-dei-titoli-pac/'),
    'cc2645bis': ('Codice civile, art. 2645-bis (trascrizione del preliminare)', NT + 'stato:regio.decreto:1942-03-16;262~art2645bis'),
    'cc1385': ('Codice civile, art. 1385 (caparra confirmatoria)', NT + 'stato:regio.decreto:1942-03-16;262~art1385'),
    'l47_40': ('Legge 28 febbraio 1985, n. 47, art. 40 (menzioni urbanistiche negli atti)', NT + 'stato:legge:1985-02-28;47~art40'),
    'dl78_19': ('D.L. 31 maggio 2010, n. 78, art. 19, comma 14 (conformità catastale)', NT + 'stato:decreto.legge:2010-05-31;78~art19'),
    'l203_1': ('Legge 3 maggio 1982, n. 203, art. 1 e art. 45 (durata e accordi in deroga)', NT + 'stato:legge:1982-05-03;203'),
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
