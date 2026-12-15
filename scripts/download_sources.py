"""Descarrega (o torna a descarregar) els fitxers originals de data/raw i en verifica l'empremta SHA-256.

Execucio:  python3 scripts/download_sources.py            # descarrega els que falten i verifica
           python3 scripts/download_sources.py --manifest # regenera data/raw/MANIFEST.csv

Les taules de l'INE s'obtenen de l'API JSON (servicios.ine.es); les seves xifres poden canviar quan
l'INE revisa les series, de manera que l'empremta registrada correspon a la data de descarrega.
"""
import csv
import hashlib
import sys
import urllib.request
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw"
H = "https://www.hacienda.gob.es/cdi/cuentas%20territorializadas/"
INE = "https://servicios.ine.es/wstempus/js/ES/DATOS_TABLA/{}?nult=60&tip=A"
IEF = "https://www.ief.es/docs/investigacion/saldosfiscales/"
SEPE = "https://sede.sepe.gob.es/es/portaltrabaja/resources/sede/datos_abiertos/datos/Gastos_Prestaciones_{}_csv.csv"
FONTS = [
    # (cami a data/raw, URL, descripcio)
    ("hacienda_scpt/scpt_2011_informe.pdf", H + "scpt%202011%20informe.pdf", "SCPT 2011, informe"),
    ("hacienda_scpt/scpt_2011_resultados.xls", H + "scpt%202011%20resultados.xls", "SCPT 2011, resultats"),
    ("hacienda_scpt/scpt_2012_informe.pdf", H + "scpt%202012%20informe.pdf", "SCPT 2012, informe"),
    ("hacienda_scpt/scpt_2012_resultados.xls", H + "scpt%202012%20resultados.xls", "SCPT 2012, resultats"),
    ("hacienda_scpt/informe_del_ministerio_scpt_13vf.pdf", H + "informe%20del%20ministerio%20scpt%2013vf.pdf", "SCPT 2013, informe"),
    ("hacienda_scpt/scpt_resultados_13v_cuadros_web.xlsx", H + "scpt%20resultados_13v_cuadros_web.xlsx", "SCPT 2013, resultats"),
    ("hacienda_scpt/informe_ministerio_scpt_2014.pdf", H + "informe_ministerio_scpt_2014.pdf", "SCPT 2014, informe"),
    ("hacienda_scpt/scpt_2014_resultados_cuadros.xlsx", H + "scpt_2014_resultados_cuadros.xlsx", "SCPT 2014, resultats"),
    ("hacienda_altres/np_2024-03-12_cuentas_territorializadas.pdf",
     "https://www.hacienda.gob.es/GabineteMinistro/notas%20prensa/2024/s.e.hacienda/12-03-24-np-datos-cuentas-territorializadas.pdf",
     "Nota de premsa d'Hisenda sobre les dades de base de 2021 publicades per l'IEF"),
    ("ief_2005/BalanzasFiscalesCCAA.pdf", "https://www.hacienda.gob.es/GabineteMinistro/Varios/BalanzasFiscalesCCAA.pdf",
     "IEF (2008): balances fiscals 2005, carrega-benefici i flux monetari"),
    ("ief_2005/Metodologia_BalanzasFiscales.pdf", "https://www.hacienda.gob.es/GabineteMinistro/Varios/Metodologia_BalanzasFiscales.pdf",
     "Comissio d'experts (2006): Informe sobre metodologia de calcul de les balances fiscals"),
    ("uriel_barberan/NBF2007.pdf", "https://www.uv.es/uriel/publicaciones/NBF2007.pdf",
     "Uriel i Barberan (2007), Fundacion BBVA, 1991-2005"),
    ("uriel_barberan/Barberan_Uriel_2018_HPE.pdf", "https://www.uv.es/uriel/publicaciones/197%202018%20HPE.pdf",
     "Barberan i Uriel (2018), Hacienda Publica Espanola 224, 1991-2011"),
    ("fedea/eee2014-03.pdf", "https://documentos.fedea.net/pubs/eee/eee2014-03.pdf",
     "de la Fuente, Barberan i Uriel (2014): metodologia SCPT i resultats 2011"),
    ("fedea/SCPT_informe_2005.pdf", "https://fedea.net/docs/hacienda-autonomica/SCPT_informe_2005.pdf",
     "de la Fuente, Barberan i Uriel: SCPT 2005"),
    ("fedea/eee2017-20.pdf", "https://documentos.fedea.net/pubs/eee/eee2017-20.pdf", "de la Fuente (2017)"),
    ("fedea/eee2019-08.pdf", "https://documentos.fedea.net/pubs/eee/eee2019-08.pdf",
     "de la Fuente: Balanzas fiscales, que son y para que sirven"),
    ("fedea/ap2024-19.pdf", "https://documentos.fedea.net/pubs/ap/2024/ap2024-19.pdf",
     "de la Fuente (2024): Las balanzas fiscales y algunas cuestiones relacionadas"),
    ("fedea/eee2023-25.pdf", "https://documentos.fedea.net/pubs/eee/2023/eee2023-25.pdf",
     "de la Fuente: liquidacio del sistema de financament autonomic de 2021 (contrast de l'IRPF normatiu)"),
    ("fedea/eee2024-26.pdf", "https://documentos.fedea.net/pubs/eee/2024/eee2024-26.pdf",
     "de la Fuente: liquidacio del sistema de financament autonomic de 2022 (quadre A.6, IRPF normatiu)"),
    # Consum territorial 2011-2014: recaptacio real de l'ITP i AJD (quadre A.4.b)
    ("fedea/delafuente_liq2011_iae.pdf", "https://ddd.uab.cat/pub/worpap/2013/hdl_2072_250494/93413.pdf",
     "de la Fuente (2013): la financiacio de les CA de regim comu el 2011 (quadre A.4.b, ITP real)"),
    ("fedea/bbva_wp14-22_liq2012.pdf", "https://www.bbvaresearch.com/wp-content/uploads/2014/09/WP14-22_Liq-Note.pdf",
     "de la Fuente (2014): la financiacio de les CA de regim comu el 2012 (quadre A.4.b, ITP real)"),
    ("fedea/eee2016-28.pdf", "https://documentos.fedea.net/pubs/eee/eee2016-28.pdf",
     "de la Fuente (2016): la liquidacio de 2014 del sistema de financament (quadre A.4.b, ITP real)"),
] + [
    # Liquidacions del sistema de financament 2011-2014 (Ministeri d'Hisenda): IVA i especials per comunitat
    (f"hacienda_liquidacions/{k.lower()}_liquidacion_{a}.pdf",
     f"https://www.hacienda.gob.es/CDI/Sist%20Financiacion%20y%20Deuda/Informaci%C3%B3nCCAA/{k}_Liquidaci%C3%B3n_{a}.pdf",
     f"Ministeri d'Hisenda, liquidacio del sistema de financament {a}: {d}")
    for a in (2011, 2012, 2013, 2014)
    for k, d in [("Texto", "text"), ("Cuadros", "quadres (1.8.2 i 1.9.3.3)"), ("Anexos", "annexos")]
] + [
    # IEF: dades de base de 2021 (publicades el 2024) i 2022 (2025), «primera fase», sense saldos
    (f"ief_2021_2022/{a}_{f}", IEF + ("" if a == 2021 else "2022_") + f, f"IEF, dades de base {a}: {d}")
    for a in (2021, 2022)
    for f, d in [("bd_ingresos.xlsx", "ingressos territorialitzats"), ("bd_gastos.xlsx", "despeses territorialitzades"),
                 ("bd_criterios.xlsx", "indicadors de repartiment"), ("presentacion_datos_DEF.pdf", "presentacio")]
] + [
    (f"sepe/Gastos_Prestaciones_{a}_csv.csv", SEPE.format(a), f"SEPE, despesa en prestacions d'atur per provincia, {a}")
    for a in (2014, 2021, 2022)
] + [
    ("ine/egatur_75714.json", "https://servicios.ine.es/wstempus/js/ES/DATOS_TABLA/75714?nult=120",
     "INE, EGATUR (taula 75714): despesa dels turistes internacionals"),
    ("ine/tabla_82284.json", INE.format(82284), "INE, Comptabilitat Regional: PIB a preus corrents"),
    ("ine/tabla_82286.json", INE.format(82286), "INE, Comptabilitat Regional: PIB, taxes de volum"),
    ("ine/tabla_2853.json", INE.format(2853), "INE, xifres oficials del padro per comunitats"),
] + [
    # Balanca entre illes (scripts/balanca_illes.py)
    ("illes/ibestat_iph_illes.json",
     "https://ibestat.es/edatos/apis/statistical-resources/v1.0/datasets/IBESTAT/000011A_000001/~latest.json",
     "Ibestat, Indicador de Pressio Humana (IPH): maxim, minim i mitjana per illa"),
    ("illes/ibestat_egatur_illes.json",
     "https://ibestat.es/edatos/apis/statistical-resources/v1.0/datasets/IBESTAT/000059A_000007/~latest.json",
     "Ibestat, despesa dels turistes per illa i lloc de residencia (EGATUR)"),
    ("illes/ibestat_egatur_partides_illes.json",
     "https://ibestat.es/edatos/apis/statistical-resources/v1.0/datasets/IBESTAT/000059A_000008/~latest.json",
     "Ibestat, despesa dels turistes per illa i partida de despesa (EGATUR): s'exclou el transport fora del paquet"),
    ("illes/ibestat_alumnat_illes.json",
     "https://ibestat.es/edatos/apis/statistical-resources/v1.0/datasets/IBESTAT/R00031A_000003/~latest.json",
     "Ibestat, alumnat d'ensenyaments no universitaris de regim general per illa i titularitat del centre"),
    # Transcrit a ma dels plans d'inversions (columna Real) de les memories dels plans d'empresa 2023 i 2024:
    # no es descarrega; la columna font de cada fila diu d'on surt
    ("illes/ports/apb_inversio_ports.csv",
     "https://www.portsdebalears.com/sites/default/files/MEMORIA%20PLAN%20DE%20EMPRESA%202023%20AP%20BALEARES%20firmado%20Ap%20PdE.pdf",
     "Autoritat Portuaria de Balears, inversio real per port 2021 i 2022 (transcripcio manual dels plans d'empresa "
     "2023 i 2024)"),
]

# Atles de distribucio de renda de les llars (INE), provincia de les Illes Balears: nomes les series
# de municipi (sense seccions ni districtes), des del 2015.
ADRH = [(f"illes/ine_adrh_{t}_municipis.json", f"https://servicios.ine.es/wstempus/js/ES/DATOS_TABLA/{t}?nult=15",
         f"INE, Atles de distribucio de renda de les llars, Illes Balears, taula {t} ({d}); nomes series municipals")
        for t, d in [(30887, "renda mitjana"), (30888, "distribucio per font d'ingressos"),
                     (30895, "indicadors demografics")]]
# Padro municipal (xifres oficials a 1 de gener), municipis de les Illes Balears
PADRO = [("illes/ine_padro_2860_municipis.json", "https://servicios.ine.es/wstempus/js/ES/DATOS_TABLA/2860?nult=15&tip=A",
          "INE, Revisio del padro municipal, Illes Balears per municipi i sexe, taula 2860 (15 anys)")]
# IRPF per municipi (AEAT): pagines web estatiques, una per municipi (scripts/aeat_irpf_municipis.py)
AEAT = [(f"illes/aeat_irpf_municipis_{a}.csv",
         "https://sede.agenciatributaria.gob.es/AEAT/Contenidos_Comunes/La_Agencia_Tributaria/Estadisticas/"
         f"Publicaciones/sites/irpfmunicipios/{a}/",
         f"AEAT, Estadistica dels declarants de l'IRPF per municipis {a}: municipis de les Illes Balears "
         "(scripts/aeat_irpf_municipis.py)") for a in range(2013, 2025)]
# Liquidacio del pressupost de la CAIB (scripts/caib_liquidacions.py) i de les entitats locals (scripts/conprel_eell.py)
CAIB = [(f"illes/caib/{a}_{n}.xlsx", f"https://www.caib.es/sites/estadistiques/ca/{p}/",
         f"CAIB, liquidacio del pressupost {a}: {d} (scripts/caib_liquidacions.py)")
        for a, p in [(2014, "2014"), (2015, "2015"), (2016, "2016_0"), (2017, "2017_0"), (2018, "liquidacio_2018"),
                     (2019, "2019p"), (2020, "2020_0_0"), (2021, "2021_0_0"), (2022, "2022_0_0"), (2023, "2023_0_0"),
                     (2024, "2024_0"), (2025, "2025_0")]
        for n, d in [("magnituds", "principals magnituds, sector public administratiu consolidat"),
                     ("ingressos_eco", "drets reconeguts per classificacio economica, consolidat"),
                     ("despeses_eco", "obligacions reconegudes per classificacio economica, consolidat"),
                     ("partides_agib", "partides de despesa de l'Administracio general, amb el codi territorial"),
                     ("ibsalut_organica", "IB-Salut, obligacions per centre gestor (gerencies)"),
                     ("partides_ssib", "partides de despesa de l'IB-Salut, amb el centre gestor i el codi territorial")]]
CONPREL = [(f"illes/conprel/{a}_{n}.csv",
            "https://serviciostelematicosext.hacienda.gob.es/SGFAL/CONPREL/Consulta/DescargaFichero"
            f"?CCAA=&TipoDato=Liquidaciones&Ejercicio={a}&TipoPublicacion=Access",
            f"Ministeri d'Hisenda, CONPREL, liquidacio {a} de les entitats locals de les Balears: {d} "
            "(scripts/conprel_eell.py)")
           for a in range(2014, 2025)
           for n, d in [("inventari", "inventari d'entitats"),
                        ("economica_cons", "classificacio economica consolidada per entitat")]]
# Electricitat per illa (Govern, Direccio General d'Energia): consum final de cada illa, per a la compensacio
# del sobrecost dels sistemes electrics no peninsulars a la balanca amb l'Estat
ENERGIA = [(f"illes/energia/caib_electricitat_{a}.xlsx",
            f"https://www.caib.es/sites/energia/ca/d/produccia_i_distribucia_de_lenergia_elactrica_a_les_illes_balears_{a}_{s}/",
            f"CAIB, Produccio i distribucio de l'energia electrica a les Illes Balears, {a} (consum final per illa)")
           for a, s in [(2021, "excel"), (2022, "excel_0_0_0")]]
SCRIPT = {**{f: "aeat_irpf_municipis.py" for f, _, _ in AEAT}, **{f: "caib_liquidacions.py" for f, _, _ in CAIB},
          **{f: "conprel_eell.py" for f, _, _ in CONPREL}}


def descarrega_adrh(p, url):
    import json
    for i in range(4):
        try:
            d = json.load(urllib.request.urlopen(url, timeout=300))
            break
        except Exception:
            if i == 3:
                raise
    d = [s for s in d if " sección " not in s["Nombre"] and " distrito " not in s["Nombre"]]
    p.write_text(json.dumps(d, ensure_ascii=False), encoding="utf-8")


ECP = ("ine/ecp_56940_ccaa.json", "https://servicios.ine.es/wstempus/js/ES/DATOS_TABLA/56940",
       "INE, Estadistica Continua de Poblacio (taula 56940): poblacio total per comunitat, series descarregades "
       "una a una amb DATOS_SERIE/<codi>?nult=200")


def descarrega_ecp(p):
    """Taula 56940: nomes les series 'Total. Todas las edades. <CCAA>' i el total nacional."""
    import json
    get = lambda u: json.load(urllib.request.urlopen(u, timeout=120))  # noqa: E731
    sel = [s for s in get(ECP[1] + "?nult=1")
           if s["Nombre"].startswith(("Total. Todas las edades.", "Total Nacional. Todas las edades. Total."))
           and s["Nombre"].endswith("Población. Número. ")]
    out = [get(f"https://servicios.ine.es/wstempus/js/ES/DATOS_SERIE/{s['COD']}?nult=200") for s in sel]
    p.write_text(json.dumps(out, ensure_ascii=False), encoding="utf-8")


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def main():
    man = RAW / "MANIFEST.csv"
    prev = {}
    if man.exists():
        prev = {r["fitxer"]: r for r in csv.DictReader(open(man, encoding="utf-8"))}
    rows, ok = [], True
    for path, url, desc in FONTS + [ECP] + ADRH + PADRO + AEAT + CAIB + CONPREL + ENERGIA:
        p = RAW / path
        if not p.exists() and (path, url, desc) == ECP:
            descarrega_ecp(p)
            print("descarregat", path)
        elif not p.exists() and (path, url, desc) in ADRH:
            p.parent.mkdir(parents=True, exist_ok=True)
            descarrega_adrh(p, url)
            print("descarregat", path)
        elif not p.exists() and path in SCRIPT:  # descarregues que fa un script propi, per anys
            import re
            import subprocess
            subprocess.run([sys.executable, str(Path(__file__).parent / SCRIPT[path]),
                            re.search(r"(20\d\d)", Path(path).name).group(1)], check=True)
            if not p.exists():  # p. ex., any encara no publicat
                print("no disponible:", path)
                continue
        elif not p.exists():
            p.parent.mkdir(parents=True, exist_ok=True)
            hd = {"User-Agent": "Mozilla/5.0"}
            if url.startswith(IEF):  # el servidor de l'IEF nomes respon amb aquestes capcaleres
                hd.update({"Accept": "*/*", "Referer": "https://www.ief.es/investigacion/saldosFiscales.vbhtml"})
            req = urllib.request.Request(url, headers=hd)
            p.write_bytes(urllib.request.urlopen(req, timeout=120).read())
            print("descarregat", path)
        h = sha(p)
        old = prev.get(path)
        if old and old["sha256"] != h and "--manifest" not in sys.argv:
            print("ATENCIO: l'empremta no coincideix amb el manifest:", path)
            ok = False
        rows.append(dict(fitxer=path, url=url, descripcio=desc, sha256=h,
                         data_descarrega=old["data_descarrega"] if old and old["sha256"] == h else date.today().isoformat()))
    if "--manifest" in sys.argv or not man.exists():
        with open(man, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0]))
            w.writeheader()
            w.writerows(rows)
        print("manifest escrit:", man)
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
