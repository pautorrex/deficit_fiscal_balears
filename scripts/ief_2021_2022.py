"""Estimacio propia de les balances fiscals de 2021 i 2022 (carrega-benefici) a partir de les dades de
base que l'IEF va publicar el 2024-2025 sense calcular-ne cap saldo.

Execucio autonoma (taula de components per revisar-la):  python3 scripts/ief_2021_2022.py
build_dataset.py n'importa calcula(any) per afegir la serie "ief2122".

Metodologia (detall a METODOLOGIA.md, seccio 5.6). Se segueixen els criteris de l'SCPT (de la Fuente,
Barberan i Uriel, 2014, quadres 8 i 9):
  * Tot el que l'IEF ja regionalitza (columnes de cada comunitat) es mante tal com ve, excepte en els
    bens publics purs (programes que l'SCPT 2014 reparteix per poblacio: defensa, exteriors, alta
    direccio, administracio general, recerca basica...), que es reparteixen sencers per poblacio, com
    a l'SCPT.
  * ITP i AJD: la part de les Balears que paguen compradors no residents a les Illes es reparteix per
    poblacio, com l'SCPT fa amb les compres dels estrangers. El 2022 es fa servir la recaptacio real de
    cada comunitat (FEDEA, quadre A.4), perque la fila de l'IEF porta la normativa en algunes.
  * La part no regionalitzada (columnes "varias comunidades", "servicios centrales", "extranjero" i
    "no regionalizado", o la fila sencera si nomes te total) es reparteix amb un indicador:
      - ingressos: hipotesis d'incidencia de l'SCPT (IRPF per residencia, IVA i especials pel consum dels
        residents, Societats 1/3 consum - 1/3 capital - 1/3 treball, la resta per poblacio...);
      - despeses: atur amb la despesa del SEPE de l'any per comunitat; classes passives amb la
        distribucio de l'SCPT 2014; interessos del deute en proporcio a la despesa; la resta de
        programes, amb la distribucio que l'SCPT 2014 va fer del mateix programa, o amb la part
        regionalitzada de la mateixa fila, o per poblacio.
  * Ambit: les 15 comunitats de regim comu + Ceuta i Melilla (agregades, com a l'SCPT). L'IEF no
    publica dades de les hisendes forals: Navarra i el Pais Basc en queden fora, i el que els
    correspondria de la despesa no regionalitzada es descompta.
  * Consolidacio amb la UE, com a l'SCPT: no es compten ni l'aportacio al pressupost de la UE
    (programa 943M) ni els fons que se'n reben com a ingres; si, la despesa que financen.
"""
import csv
import io
import json
import re
import sys
import unicodedata
from pathlib import Path

import openpyxl

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import RAW  # noqa: E402

DIR = RAW / "ief_2021_2022"
RC = ["AN", "AR", "AS", "IB", "CN", "CB", "CL", "CM", "CT", "VC", "EX", "GA", "MD", "MC", "RI", "CEML"]
FOR = ["NC", "PV"]
ES = RC + FOR

COL = {"ANDALUCIA": "AN", "ARAGON": "AR", "CANARIAS": "CN", "CANTABRIA": "CB", "CASTILLA-LA MANCHA": "CM",
       "CASTILLA-LEON": "CL", "CATALUNA": "CT", "COMUNIDAD VALENCIANA": "VC", "EXTREMADURA": "EX",
       "GALICIA": "GA", "ILLES BALEARS": "IB", "LA RIOJA": "RI", "MADRID": "MD",
       "PRINCIPADO DE ASTURIAS": "AS", "REGION DE MURCIA": "MC", "CEUTA": "CEML", "MELILLA": "CEML",
       "NAVARRA": "NC", "PAIS VASCO": "PV"}
REST = ("VARIAS", "SERVICIOS", "EXTRANJ", "NO REGION")


def _norm(s):
    s = unicodedata.normalize("NFKD", str(s)).encode("ascii", "ignore").decode()
    return re.sub(r"\s+", " ", s).strip().upper()


def _num(v):
    return float(v) if isinstance(v, (int, float)) else 0.0


# ------------------------------------------------------------------------------------------------
# Lectura dels llibres de l'IEF
# ------------------------------------------------------------------------------------------------
def llegeix(fitxer):
    """Llista de files {full, etiqueta, codi, total, reg:{unitat: M EUR}, resta: M EUR}."""
    wb = openpyxl.load_workbook(fitxer, data_only=True, read_only=True)
    out = []
    for ws in wb.worksheets:
        rows = list(ws.iter_rows(values_only=True))
        hi = next((i for i, r in enumerate(rows) if any(_norm(v).startswith("ANDALUC") for v in r if v)), None)
        if hi is None:
            continue
        hdr = [_norm(v) if v is not None else "" for v in rows[hi]]
        ia = next(i for i, v in enumerate(hdr) if v.startswith("ANDALUC"))
        itot = next((i for i, v in enumerate(hdr[:ia]) if "TOTAL" in v), None)
        unit = {i: COL[v] for i, v in enumerate(hdr) if v in COL}
        rest = [i for i, v in enumerate(hdr) if v.startswith(REST)]
        assert len(unit) >= 17 and len(rest) == 4, (fitxer, ws.title, hdr)
        concepte = ""
        for r in rows[hi + 1:]:
            labs = [str(r[i]).strip() for i in range(ia) if i != itot and r[i] is not None
                    and not isinstance(r[i], (int, float))]
            if not labs:
                continue
            # la primera columna buida vol dir que la fila continua el concepte anterior ("Valor real")
            if r[0] is None or (isinstance(r[0], str) and not r[0].strip()):
                if not re.match(r"^\d{3}[A-Z]$", labs[0]):
                    labs = [concepte] + labs
            else:
                concepte = labs[0]
            et = " | ".join(labs)
            m = re.search(r"\b(\d{3}[A-Z])\b", et)
            reg = {}
            for i, u in unit.items():
                reg[u] = reg.get(u, 0.0) + _num(r[i] if i < len(r) else None) / 1000
            resta = sum(_num(r[i] if i < len(r) else None) for i in rest) / 1000
            total = _num(r[itot]) / 1000 if itot is not None else None
            if not any(reg.values()) and not resta and total:
                resta = total  # fila amb nomes el total nacional
            if not any(reg.values()) and not resta:
                continue
            out.append(dict(full=ws.title, etiqueta=et, codi=m.group(1) if m else None, total=total,
                            reg=reg, resta=resta))
    return out


def criteris(fitxer):
    wb = openpyxl.load_workbook(fitxer, data_only=True, read_only=True)
    ws = wb.worksheets[0]
    rows = list(ws.iter_rows(values_only=True))
    hdr = [_norm(v) if v is not None else "" for v in rows[0]]
    unit = {i: COL[v] for i, v in enumerate(hdr) if v in COL}
    out = {}
    for r in rows[1:]:
        if not r[0]:
            continue
        d = {}
        for i, u in unit.items():
            d[u] = d.get(u, 0.0) + _num(r[i])
        out[str(r[0]).strip()] = d
    return out


def crit(C, *noms):
    for n in noms:
        for k, v in C.items():
            if k.lower().startswith(n.lower()):
                return v
    raise KeyError(noms)


# ------------------------------------------------------------------------------------------------
# Fonts externes: SEPE (atur), INE (EGATUR) i SCPT 2014 (distribucio de cada programa)
# ------------------------------------------------------------------------------------------------
SEPE_CA = {"Andalucía": "AN", "Aragón": "AR", "Asturias, Principado de": "AS", "Balears, Illes": "IB",
           "Canarias": "CN", "Cantabria": "CB", "Castilla y León": "CL", "Castilla - La Mancha": "CM",
           "Cataluña": "CT", "Comunitat Valenciana": "VC", "Extremadura": "EX", "Galicia": "GA",
           "Madrid, Comunidad de": "MD", "Murcia, Región de": "MC", "Navarra, Comunidad Foral de": "NC",
           "País Vasco": "PV", "Rioja, La": "RI", "Ceuta": "CEML", "Melilla": "CEML"}


def sepe(any_):
    f = RAW / "sepe" / f"Gastos_Prestaciones_{any_}_csv.csv"
    d = {}
    for r in csv.reader(io.open(f, encoding="latin1"), delimiter=";"):
        if len(r) < 7 or not r[0].strip().isdigit() or r[3].strip() not in SEPE_CA:
            continue
        v = float(r[6].replace(".", "").replace(",", ".")) if "," in r[6] else float(r[6] or 0)
        u = SEPE_CA[r[3].strip()]
        d[u] = d.get(u, 0.0) + v / 1000
    assert set(d) == set(ES), d.keys()
    return d


def egatur_total(any_):
    d = json.load(open(RAW / "ine" / "egatur_75714.json", encoding="utf-8"))
    s = next(s for s in d if s["Nombre"].startswith("Gasto total. Total Nacional. Turista. Dato base"))
    pts = [p["Valor"] for p in s["Data"] if p["Anyo"] == any_]
    assert len(pts) == 12
    return sum(pts)


SCPT_COL = {"An": "AN", "Ar": "AR", "As": "AS", "Ba": "IB", "Cana": "CN", "Cnt": "CB", "CyL": "CL",
            "C-M": "CM", "Cat": "CT", "Va": "VC", "Ex": "EX", "Ga": "GA", "Ma": "MD", "Mu": "MC",
            "Na": "NC", "PV": "PV", "Ri": "RI", "CyMel": "CEML"}


def scpt2014():
    """{codi: {unitat: M EUR}} de despeses (programes) i ingressos (I...) imputats per l'SCPT 2014."""
    wb = openpyxl.load_workbook(RAW / "hacienda_scpt" / "scpt_2014_resultados_cuadros.xlsx",
                                data_only=True, read_only=True)
    out = {}
    for r in wb["Gasto_o_ing_total"].iter_rows(values_only=True):
        v = [x for x in r if x is not None]
        if v and v[0] == "An":
            cols = v
            continue
        if len(v) == 21 and isinstance(v[0], str) and re.match(r"^[0-9A-Z]{4,5}(_\d)?$", v[0].strip()):
            out[v[0].strip()] = {SCPT_COL[c]: x / 1000 for c, x in zip(cols[:18], v[2:20])}
    return out


SCPT14 = None


def es_bens_publics(codi):
    """Programes que l'SCPT 2014 reparteix 100 % per poblacio (bens publics purs: defensa, relacions
    exteriors, alta direccio de l'Estat, administracio general, recerca basica...). Es detecten
    perque la seva distribucio coincideix amb la de la poblacio (la de 121M, defensa)."""
    d = prog14(codi) if codi else None
    if d is None:
        return False
    ref = SCPT14["121M"]
    sd, sr = sum(d.values()), sum(ref.values())
    return max(abs(d[u] / sd - ref[u] / sr) for u in ref) < 2e-4


def prog14(codi):
    """Distribucio SCPT 2014 del programa: codi exacte o variant general (_1)."""
    for k in (codi, codi + "_1"):
        if k in SCPT14 and sum(SCPT14[k].values()) > 0:
            return SCPT14[k]
    return None


# ------------------------------------------------------------------------------------------------
# Repartiment
# ------------------------------------------------------------------------------------------------
def quotes(ind, domini):
    s = sum(ind.get(u, 0.0) for u in domini)
    return {u: ind.get(u, 0.0) / s for u in domini}


def imputa(fila, ind, domini, criteri):
    """Part regionalitzada + resta repartida amb ind sobre el domini; retorna {unitat: M EUR} (ES)."""
    q = quotes(ind, domini)
    v = {u: fila["reg"].get(u, 0.0) + fila["resta"] * q.get(u, 0.0) for u in ES}
    fila["criteri"] = criteri
    return v


def _clau_ss(f):
    return re.sub(r"^\d+\s*", "", f["etiqueta"].split("|")[0]).strip().lower()[:25]


def homogeneitza_ss(ING, GAS):
    """El fitxer de 2021 de la Seguretat Social no porta les transferencies no contributives
    (complements a minims, ingres minim vital, proteccio familiar, farmacia...), ni la despesa de
    funcionament, ni alguns ingressos menors; el de 2022 si. Per fer comparables els dos anys,
    s'hi afegeixen aquestes files amb la distribucio territorial de 2022, escalades amb la relacio
    2021/2022 de les files que hi ha tots dos anys."""
    I22 = llegeix(DIR / "2022_bd_ingresos.xlsx")
    G22 = llegeix(DIR / "2022_bd_gastos.xlsx")
    out = []
    for L21, L22 in ((ING, I22), (GAS, G22)):
        s21 = [f for f in L21 if f["full"].lower().startswith("seguridad")]
        s22 = [f for f in L22 if f["full"].lower().startswith("seguridad")]
        k21 = {_clau_ss(f) for f in s21}
        comuns22 = [f for f in s22 if _clau_ss(f) in k21]
        tot = lambda L: sum(sum(f["reg"].values()) + f["resta"] for f in L)  # noqa: E731
        esc = tot(s21) / tot(comuns22)
        noves = []
        for f in s22:
            if _clau_ss(f) not in k21:
                g = dict(f, reg={u: x * esc for u, x in f["reg"].items()}, resta=f["resta"] * esc,
                         etiqueta=f["etiqueta"] + f" [estimat amb la distribucio de 2022 x {esc:.4f}]")
                noves.append(g)
        out.append(L21 + noves)
    return out


IRPF_FEDEA = {2021: "eee2023-25.pdf", 2022: "eee2024-26.pdf"}
NOM_FEDEA = {"Cataluña": "CT", "Galicia": "GA", "Andalucía": "AN", "Asturias": "AS", "Cantabria": "CB",
             "La Rioja": "RI", "Murcia": "MC", "Valencia": "VC", "Aragón": "AR", "C-La Mancha": "CM",
             "Canarias": "CN", "Extremadura": "EX", "Baleares": "IB", "Madrid": "MD", "Cast. y León": "CL"}


def irpf_liquidacio(any_, col=0):
    """Quadre A.6 de de la Fuente (FEDEA, EEE 2023/25 i 2024/26), font: liquidacio del sistema de
    financament de l'any (Ministeri d'Hisenda), M€ sense capacitat normativa.
    col: 0 IRPF, 1 IVA, 2 impostos especials (sense electricitat)."""
    from common import pdf_text
    L = pdf_text(RAW / "fedea" / IRPF_FEDEA[any_])
    i = next(n for n, l in enumerate(L) if "Cuadro A.6:" in l and str(any_) in l)
    out = {}
    num = r"([\d.]+)\s+" * (col + 1)
    for l in L[i:i + 30]:
        for nom, codi in NOM_FEDEA.items():
            m = re.match(r"\s*" + re.escape(nom) + r"\s+" + num, l)
            if m:
                out[codi] = float(m.group(col + 1).replace(".", ""))
        m = re.match(rf"\s*Total {any_}\s+" + num, l)
        if m:
            tot = float(m.group(col + 1).replace(".", ""))
    assert len(out) == 15 and abs(sum(out.values()) - tot) <= 8, (any_, col, out)
    return out


# ITP i AJD. L'SCPT l'imputa pel consum i les compres d'habitatge segons la residencia del comprador
# (de la Fuente, Barberan i Uriel 2014, quadre 9), no on es recapta. El resultat implicit a l'SCPT 2014 es
# la relacio, per a cada comunitat, entre la seva quota de carrega (I127) i la de recaptacio (FP023_1):
# a les Balears, 0,44 (l'SCPT en treu de les Illes el 56 % del que s'hi recapta). Criteri central: la
# recaptacio de l'any de cada comunitat multiplicada per aquesta relacio i escalada al total.
# Proves: "itp_scpt14" (la distribucio de la carrega de l'SCPT 2014 tal com ve) i "itp_nores25" (el
# criteri anterior: nomes es treu de les Balears el 25 %, per poblacio).
ITP_NORES_IB = 0.25


def itp_relacio():
    """{unitat: quota de carrega / quota de recaptacio de l'ITP i AJD a l'SCPT 2014} (regim comu)."""
    car, rec = SCPT14["I127"], SCPT14["FP023_1"]
    sc, sr = sum(car[u] for u in RC), sum(rec[u] for u in RC)
    return {u: (car[u] / sc) / (rec[u] / sr) if rec[u] > 0 else 1.0 for u in RC}


# Compensacio dels sobrecostos de generacio dels sistemes electrics no peninsulars (Balears, Canaries,
# Ceuta i Melilla) a carrec dels PGE de 2021: 489.806.222,41 EUR (credit dels PGE 2021, segons la CNMC,
# resolucio de liquidacio 3917646). El 2022 l'IEF la regionalitza dins el programa 425A dels organismes
# (782 M EUR); el 2021 no, i el programa ve sencer sense repartir. Es reparteix amb la distribucio que
# l'IEF fa servir el 2022.
COMP_TNP_2021 = 489.806


_G22 = None


def gastos22():
    global _G22
    if _G22 is None:
        _G22 = llegeix(DIR / "2022_bd_gastos.xlsx")
    return _G22


def fila22(full, codi):
    """Part regionalitzada (agregada) de les files de 2022 d'aquest full i programa."""
    reg = {u: 0.0 for u in ES}
    for f in gastos22():
        if f["full"].startswith(full) and f["codi"] == codi:
            for u in ES:
                reg[u] += f["reg"][u]
    return reg

# ITP i AJD de 2022, recaptacio real per comunitat (M EUR): de la Fuente, FEDEA EEE 2024/26, quadre A.4.b.
# La fila "Valor real" de l'IEF de 2022 porta, en algunes comunitats (Balears, Catalunya, Valencia,
# Andalusia, Canaries, Asturies), la recaptacio normativa; el 2021 coincideix amb la real (10.502 M EUR).
ITP_REAL_2022 = {"CT": 2871, "GA": 354, "AN": 1977, "AS": 168, "CB": 175, "RI": 51, "MC": 280, "VC": 1770,
                 "AR": 246, "CM": 380, "CN": 424, "EX": 132, "IB": 990, "MD": 1841, "CL": 373}


def es_mrr(etiqueta):
    """Fila de fons extraordinaris europeus: MRR (componentes Cxx.Iyy al 2022) o REACT-UE."""
    e = etiqueta or ""
    return bool(re.search(r"\bC\d+\.I\d+", e)) or "Recuperaci" in e or "REACT" in e


def calcula(any_, variant=()):
    """variant: proves de sensibilitat ("theta0", "atur_scpt14", "programes_pob", "irpf_ief", "sense_homog",
    "iva_territorial": IVA per l'indice de consum del sistema de financament, turistes inclosos, com la Generalitat;
    "bens_publics_ief": en els bens publics purs es mante la part que l'IEF localitza;
    "sense_mrr": sense la despesa del Mecanisme de Recuperacio i Resiliencia ni de REACT-UE;
    "itp_recaptacio": l'ITP es compta on es recapta, sense corregir el dels no residents;
    "itp_scpt14": l'ITP amb la distribucio de la carrega de l'SCPT 2014; "itp_nores25": criteri anterior;
    "tnp_scpt14": el 2021, la compensacio extrapeninsular amb la distribucio del programa 492M_3 de l'SCPT 2014 (CNMC);
    "sense_tnp": el 2021, sense regionalitzar la compensacio extrapeninsular (criteri anterior);
    "feaga_pob": el 2021, el FEAGA per poblacio (criteri anterior);
    "r425a_scpt14": la resta del 425A amb la distribucio del 425A_1 de l'SCPT 2014 (criteri anterior);
    "deute_sense_fin": interessos sense el financament territorial a la base (criteri anterior);
    "itp_ief": el 2022, l'ITP de la fila de l'IEF en lloc de la recaptacio real)."""
    global SCPT14
    if SCPT14 is None:
        SCPT14 = scpt2014()
    pre = "2022_" if any_ == 2022 else "2021_"
    ING = llegeix(DIR / f"{pre}bd_ingresos.xlsx")
    GAS = llegeix(DIR / f"{pre}bd_gastos.xlsx")
    C = criteris(DIR / f"{pre}bd_criterios.xlsx")
    if any_ == 2021 and "sense_homog" not in variant:
        ING, GAS = homogeneitza_ss(ING, GAS)
    if any_ == 2022 and "itp_ief" not in variant:
        for f in ING + GAS:
            if f["etiqueta"].startswith("ITP") and "real" in f["etiqueta"].lower():
                f["reg"] = {u: float(ITP_REAL_2022.get(u, 0.0)) for u in f["reg"]}
                f["resta"] = 0.0
                f["total"] = sum(f["reg"].values())
    C22 = criteris(DIR / "2022_bd_criterios.xlsx")  # indicadors que el fitxer de 2021 no porta

    POB = crit(C, "Población ambos sexos", "Población")
    PIB = crit(C, "PIB")
    CONS = crit(C, "Gasto en consumo final de los hogares", "Consumo final de los hogares")
    RA = crit(C, "Remuneración de asalariados")
    EEB = crit(C, "Excedente de explotación bruto", "Excedente bruto de explotación")
    EFECT = {u: crit(C22, "Efectivos de la Administración del Estado")[u]
             + crit(C22, "Efectivos de las Fuerzas Armadas y Fuerzas")[u]
             + crit(C22, "Efectivos de la Administracion de Justicia")[u] for u in ES}
    PRIMES = crit(C22, "Gasto en primas de seguros")
    LOTER = crit(C22, "Gasto en ventas de Loterias")
    APOST = crit(C22, "Gasto en Apuestas Mutuas")
    VEHIC = crit(C22, "Parque de veh")
    # Consum per residencia (carrega-benefici): el consum dels turistes estrangers es reparteix per
    # poblacio (convencio de l'SCPT). theta = pes del consum dels no residents en el consum interior.
    T = egatur_total(any_)
    theta = 0.0 if "theta0" in variant else T / (T + sum(CONS[u] for u in ES) / 1000)
    qpob = quotes(POB, RC)

    # IRPF: rendiment normatiu del tram autonomic (sense capacitat normativa) a la liquidacio
    # definitiva de l'any, que es distribueix per residencia del contribuent. Ceuta i Melilla: rati
    # de l'SCPT 2014. La fila «valor normativo» de l'IEF esta en termes pressupostaris (entregues a
    # compte): el 2022 coincideix exactament amb la liquidacio, pero el 2021 no.
    irpf_row = next(f for f in GAS if f["full"].startswith("Financiaci") and f["etiqueta"].startswith("IRPF")
                    and "normativo" in f["etiqueta"].lower())
    IRPF = ({u: irpf_row["reg"][u] for u in RC} if "irpf_ief" in variant else dict(irpf_liquidacio(any_)))
    i14 = SCPT14["I111"]
    IRPF["CEML"] = sum(IRPF.values()) * i14["CEML"] / sum(i14[u] for u in RC if u != "CEML")

    def consum(k):
        cq = quotes({u: CONS[u] * k.get(u, 1.0) for u in RC}, RC)
        return {u: (1 - theta) * cq[u] + theta * qpob[u] for u in RC}

    # IVA: Canaries (IGIC) i Ceuta i Melilla (IPSI) no en paguen pel seu consum.
    IVA = consum({"CN": 0.0, "CEML": 0.0})
    # Especials: Canaries i Ceuta i Melilla en paguen molt menys; s'escala el seu consum amb la
    # relacio especials/habitant de l'SCPT 2014 respecte de la resta.
    e14 = SCPT14["I122"]
    k_ie = {}
    for u in ("CN", "CEML"):
        resta = [x for x in RC if x not in ("CN", "CEML")]
        k_ie[u] = (e14[u] / POB[u]) / (sum(e14[x] for x in resta) / sum(POB[x] for x in resta))
    IIEE = consum(k_ie)
    if "iva_territorial" in variant:
        # Com la Generalitat: els indicadors de l'INE per a la cessio de l'IVA i dels especials del
        # sistema de financament (consum fet al territori, turistes inclosos), via la liquidacio de l'any.
        IVA = quotes(irpf_liquidacio(any_, 1), RC)
        ie = quotes(irpf_liquidacio(any_, 2), RC)
        IIEE = {u: ie.get(u, 0.0) * (1 - IIEE["CEML"]) for u in RC}
        IIEE["CEML"] = consum(k_ie)["CEML"]
    CONSRC = consum({})
    SOC = {u: (CONSRC[u] + quotes(EEB, RC)[u] + quotes(RA, RC)[u]) / 3 for u in RC}
    # Cotitzacions socials regionalitzades (Seguretat Social): indicador per a les quotes del SEPE i FOGASA
    COT = {u: 0.0 for u in ES}
    for f in ING:
        if f["full"].startswith("Seguridad Social"):
            for u in ES:
                COT[u] += max(f["reg"][u], 0.0)

    # -------------------------------------------------------------------- ingressos
    ingr = {u: 0.0 for u in ES}
    comp = []

    def suma(dest, v, fila, tipus):
        for u in ES:
            dest[u] += v[u]
        comp.append(dict(tipus=tipus, full=fila["full"], etiqueta=fila["etiqueta"], criteri=fila.get("criteri"),
                         total=sum(v.values()), **{u: v[u] for u in ES}))

    for f in ING:
        e = f["etiqueta"].lower()
        if f["full"].startswith("Fondos"):
            continue  # consolidacio amb la UE
        if f["full"].startswith(("Tributos", "Impuestos ced")):
            if e.startswith("irpf"):
                v = imputa(f, IRPF, RC, "IRPF: quota normativa de la liquidació del sistema de finançament")
            elif e.startswith("iva"):
                v = imputa(f, IVA, RC, "IVA: consum dels residents; el dels turistes estrangers, per població")
            elif e.startswith(("alcohol", "productos intermedios", "cerveza", "tabaco", "hidrocarburos")) and not any(f["reg"].values()):
                v = imputa(f, IIEE, RC, "Impostos especials: consum dels residents")
            else:
                v = imputa(f, qpob, RC, "Regionalitzat per l'IEF (tributs cedits)")
                if e.startswith("itp") and not ({"itp_recaptacio", "iva_territorial"} & set(variant)):
                    # Carrega de l'ITP i AJD per residencia del comprador, com l'SCPT (vegeu itp_relacio).
                    # Amb el consum territorial no s'aplica: aquell criteri compta els impostos on es paguen.
                    tot = sum(v.values())
                    if "itp_nores25" in variant:
                        x = v["IB"] * ITP_NORES_IB
                        v = {u: v[u] - (x if u == "IB" else 0.0) + x * qpob.get(u, 0.0) for u in ES}
                    else:
                        if "itp_scpt14" in variant:
                            k = {u: SCPT14["I127"][u] for u in RC}
                            f["criteri"] = "ITP i AJD: distribució de la càrrega a l'SCPT 2014"
                        else:
                            rel = itp_relacio()
                            k = {u: v[u] * rel[u] for u in RC}
                            f["criteri"] = ("ITP i AJD: recaptació de l'any × relació càrrega/recaptació "
                                            "de l'SCPT 2014 (residència del comprador)")
                        q = quotes(k, RC)
                        v = {u: tot * q.get(u, 0.0) for u in ES}
        elif f["full"].startswith("Otros ingresos"):
            if "sociedades" in e:
                v = imputa(f, SOC, RC, "Societats: 1/3 consum, 1/3 excedent brut, 1/3 remuneració d'assalariats")
            elif e.startswith("irnr"):
                v = imputa(f, POB, RC, "Població")
            elif "derechos pasivos" in e:
                v = imputa(f, EFECT, ES, "Efectius de l'Administració de l'Estat")
            elif "aranceles" in e or "electrica" in e or "carb" in e or "plásticos" in e or "fluorados" in e \
                    or "digitales" in e or "otros impuestos indirectos" in e:
                v = imputa(f, CONSRC, RC, "Consum dels residents")
            elif "primas de seguros" in e:
                v = imputa(f, PRIMES, RC, "Despesa en primes d'assegurances")
            elif "apuestas" in e:
                v = imputa(f, APOST, RC, "Despesa en apostes mútues")
            elif "loterias" in e or "selae" in e:
                v = imputa(f, LOTER, ES, "Vendes de loteries")
            elif "transacciones financieras" in e:
                v = imputa(f, EEB, RC, "Excedent brut d'explotació")
            else:
                v = imputa(f, POB, ES, "Població (altres ingressos)")
        elif f["full"].startswith("Ingresos OOAA"):
            if any(x in e for x in ("muface", "mugeju", "isfas")):
                v = imputa(f, EFECT, ES, "Efectius de l'Administració de l'Estat")
            elif any(x in e for x in ("sepe", "fogasa")):
                v = imputa(f, COT, ES, "Cotitzacions socials regionalitzades")
            elif "tr" in e and "fico" in e:
                v = imputa(f, VEHIC, ES, "Parc de vehicles")
            else:
                v = imputa(f, POB, ES, "Població")
        elif f["full"].startswith(("Seguridad", "Mutuas")):
            v = imputa(f, f["reg"], ES, "Regionalitzat per l'IEF; la resta, en proporció")
        else:
            continue  # empreses publiques: ingressos de gestio (no tributaris), no s'inclouen
        suma(ingr, v, f, "ingres")

    # -------------------------------------------------------------------- despeses
    desp = {u: 0.0 for u in ES}
    desp_deute_base = {u: 0.0 for u in ES}
    pendents = []
    SEPE = sepe(any_)
    for f in GAS:
        e = f["etiqueta"].lower()
        full = f["full"]
        if full.startswith("Financiaci"):
            if "normativo" in e and not e.startswith("tasas"):
                continue  # es fa servir el valor real (el que s'ha transferit)
            v = imputa(f, POB, RC, "Regionalitzat per l'IEF (finançament territorial)")
            suma(desp, v, f, "despesa")
            # Base dels interessos (SCPT, quadre 8): s'hi inclouen les transferencies del sistema
            # (fons, PIE, COVID...), no els tributs cedits a comunitats i ajuntaments.
            tribut = ("valor real" in e or "valor normativo" in e or "canones" in e or e.startswith(
                ("irpf", "iva", "alcohol", "productos intermedios", "cerveza", "tabacos", "hidrocarburos", "electricidad")))
            if not tribut and "deute_sense_fin" not in variant:
                for u in ES:
                    desp_deute_base[u] += v[u]
            continue
        if f["codi"] == "943M":
            continue  # aportacio al pressupost de la UE: consolidacio amb la UE
        if "sense_mrr" in variant and full.startswith("Fondos") and es_mrr(f["etiqueta"]):
            continue  # prova: sense el Mecanisme de Recuperacio i Resiliencia ni REACT-UE, com la Generalitat
        if f["codi"] == "951M":
            pendents.append(f)
            continue
        if any_ == 2021 and f["codi"] == "425A" and full.startswith("Gastos OOAA") and "sense_tnp" not in variant:
            # Compensacio extrapeninsular (vegeu COMP_TNP_2021): fila a part, regionalitzada
            k = SCPT14["492M_3"] if "tnp_scpt14" in variant else fila22("Gastos OOAA", "425A")
            q = quotes(k, ES)
            g = dict(f, etiqueta=f["etiqueta"] + " [compensació dels sistemes elèctrics no peninsulars]",
                     reg={u: COMP_TNP_2021 * q[u] for u in ES}, resta=0.0, total=COMP_TNP_2021)
            g["criteri"] = ("Compensació extrapeninsular (PGE 2021): distribució de l'SCPT 2014" if "tnp_scpt14" in variant
                            else "Compensació extrapeninsular (PGE 2021): distribució de l'IEF 2022")
            suma(desp, g["reg"], g, "despesa")
            for u in ES:
                desp_deute_base[u] += g["reg"][u]
            f = dict(f, resta=f["resta"] - COMP_TNP_2021, total=f["total"] - COMP_TNP_2021)
        if (any_ == 2021 and f["codi"] == "412M" and full.startswith("Fondos") and "feaga_pob" not in variant):
            # FEAGA: el 2021 l'IEF no el regionalitza; es fa servir la seva distribucio de 2022
            suma(desp, imputa(f, fila22("Fondos", "412M"), ES, "FEAGA: distribució de l'IEF 2022"), f, "despesa")
            continue
        own = sum(f["reg"][u] for u in ES)
        if f["codi"] == "425A" and f["resta"] and "r425a_scpt14" not in variant:
            # La resta del 425A (ajudes i transferencies al sistema energetic d'ambit estatal): per poblacio.
            # La clau 425A_1 de l'SCPT 2014 (un programa de 333 M EUR) no hi es representativa.
            v = imputa(f, POB, ES, "Programa 425A, part no regionalitzada: població")
        elif f["codi"] == "251M":
            v = imputa(f, SCPT14["251M_1"] if "atur_scpt14" in variant else SEPE, ES,
                       "Despesa en prestacions del SEPE de l'any per comunitat")
        elif f["codi"] in ("211N", "211O", "219N"):
            v = imputa(f, SCPT14["211N"], ES, "Distribució de les classes passives a l'SCPT 2014")
        elif es_bens_publics(f["codi"]) and not full.lower().startswith(("seguridad", "mutuas", "fondos", "inv")):
            # Bens publics purs: tot el programa per la poblacio de l'any, com fa l'SCPT. Variant
            # "bens_publics_ief": es mante la part que l'IEF localitza (bases, centres, seus).
            if "bens_publics_ief" not in variant:
                g = dict(f, reg={u: 0.0 for u in ES}, resta=sum(f["reg"].values()) + f["resta"])
                v = imputa(g, POB, ES, "Bé públic pur: tot el programa per població (SCPT)")
                f["criteri"] = g["criteri"]
            else:
                v = imputa(f, POB, ES, "Bé públic pur: part localitzada per l'IEF; la resta, per població")
        elif f["resta"] == 0:
            v = imputa(f, POB, ES, "Regionalitzat per l'IEF")
        elif "programes_pob" in variant and not full.lower().startswith(("seguridad", "mutuas", "fondos", "inv")):
            v = imputa(f, POB, ES, "Població (prova de sensibilitat)")
        elif f["codi"] and prog14(f["codi"]) and not full.lower().startswith(("seguridad", "mutuas", "fondos", "inv")):
            v = imputa(f, prog14(f["codi"]), ES, f"Distribució del programa {f['codi']} a l'SCPT 2014")
        elif own > 0 and own >= 0.5 * (own + abs(f["resta"])):
            v = imputa(f, f["reg"], ES, "Part regionalitzada de la mateixa fila")
        else:
            v = imputa(f, POB, ES, "Població")
        suma(desp, v, f, "despesa")
        if not full.lower().startswith("fondos"):
            for u in ES:
                desp_deute_base[u] += v[u]
    # Interessos del deute (SCPT, quadre 8): en proporcio a la despesa que ha pogut ser financada amb
    # deute (sense els tributs cedits a comunitats i ajuntaments ni els fons europeus)
    for f in pendents:
        v = imputa(f, desp_deute_base, ES, "Interessos del deute: en proporció a la despesa (sense tributs cedits ni fons UE)")
        suma(desp, v, f, "despesa")

    res = {u: dict(ingressos_meur=ingr[u], despeses_meur=desp[u], poblacio=POB[u], pib_meur=PIB[u] / 1000)
           for u in RC}
    info = dict(theta=theta, egatur=T)
    return res, comp, info


if __name__ == "__main__":
    import pandas as pd
    for y in (2021, 2022):
        res, comp, info = calcula(y)
        df = pd.DataFrame(res).T
        df["saldo"] = df.despeses_meur - df.ingressos_meur
        D = df.saldo.sum()
        df["rel"] = df.saldo - D * df.poblacio / df.poblacio.sum()
        df["rel_pct"] = df.rel / df.pib_meur * 100
        print(y, "theta", round(info["theta"], 4), "ingr", round(df.ingressos_meur.sum()), "desp",
              round(df.despeses_meur.sum()), "D", round(D))
        print(df[["ingressos_meur", "despeses_meur", "saldo", "rel", "rel_pct"]].round(1).to_string())
        c = pd.DataFrame(comp)
        c.to_csv(Path(sys.argv[1]) / f"ief_comp_{y}.csv" if len(sys.argv) > 1 else sys.stdout, index=False)
