"""Parseja les taules de saldos fiscals de Uriel i Barberan (2007, Cuadro 5.1, euros corrents)
i de Barberan i Uriel (2018, Tabla A1, M EUR de 2011) a partir del text extret amb pdftotext -layout.
Retorna DataFrames llargs: ccaa, any, concepte (Ingresos/Gastos/Saldos), valor."""
import re, sys, pandas as pd

NUM = r"[–-]?\d{1,3}(?:\.\d{3})*(?:,\d+)?"

def to_float(s):
    s = s.replace("–", "-").replace(".", "").replace(",", ".")
    return float(s)

CCAA_2007 = ["Andalucía","Aragón","Canarias","Cantabria","Castilla-La Mancha","Castilla y León","Cataluña",
             "Ciudad de Ceuta","Ciudad de Melilla","Comunidad Foral de Navarra","Comunidad de Madrid",
             "Comunitat Valenciana","Extremadura","Galicia","Illes Balears","La Rioja","País Vasco",
             "Principado de Asturias","Región de Murcia","España"]

def parse_block(lines, names, years_per_row, start, end):
    """Recorre linies [start,end) i assigna files Ingresos/Gastos/Saldos al darrer nom de CCAA vist.
    years_per_row: llista de llistes d'anys, en l'ordre en que apareixen els blocs de columnes."""
    out = []
    cur = None
    for ln in lines[start:end]:
        s = ln.strip()
        if s in names:
            cur = s; continue
        m = re.match(r"^(Ingresos|Gastos|Saldos)\s+(.*)$", s)
        if m and cur:
            vals = [to_float(x) for x in re.findall(NUM, m.group(2))]
            out.append((cur, m.group(1), vals))
    return out

CCAA_2018 = ["Andalucía","Aragón","Asturias","Baleares","Canarias","Cantabria","Castilla-La Mancha","Castilla y León",
             "Cataluña","C. Valenciana","Extremadura","Galicia","Madrid","Murcia","Navarra","País Vasco","Rioja",
             "Ceuta","Melilla","España"]

def parse_bu2018_table(lines, start, end):
    """Taula A1/A2/A3 de Barberan i Uriel (2018): primer bloc amb noms i 10 anys (1991-2000),
    despres files nomes numeriques amb 11 anys (2001-2011) en el mateix ordre."""
    data, pending, cur = {}, [], None
    for ln in lines[start:end]:
        s = ln.strip()
        if s in CCAA_2018:
            cur = s; continue
        m = re.match(r"^(Ingresos|Gastos|Saldos)\s+(.*)$", s)
        if m and cur:
            vals = [to_float(x) for x in re.findall(NUM, m.group(2))]
            assert len(vals) == 10, (cur, m.group(1), vals)
            data[(cur, m.group(1))] = vals
            pending.append((cur, m.group(1)))
            continue
        toks = s.split()
        if len(toks) == 11 and all(re.fullmatch(NUM, t) for t in toks):
            key = pending.pop(0)
            data[key] = data[key] + [to_float(t) for t in toks]
    assert not pending, pending
    return data
