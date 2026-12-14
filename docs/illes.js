// Balança fiscal de cada illa (data/balanca_illes.json, de scripts/balanca_illes.py).
// Es pot incloure en una altra pàgina (l'Observatori del finançament) amb els atributs data-prefix (prefix dels
// identificadors dels elements), data-dades (adreça del JSON) i data-balances (les balances que es poden triar,
// separades per comes: govern, estat) a l'etiqueta <script>. Si només n'hi ha una, no surt el selector.
(function () {
  "use strict";
  var CFG = (document.currentScript && document.currentScript.dataset) || {};
  var P = CFG.prefix || "", DADES = CFG.dades || "data/balanca_illes.json";
  var $ = function (id) { return document.getElementById(P + id); };
  var COL = { "Mallorca": "#257de0", "Menorca": "#f47230", "Eivissa": "#00b894", "Formentera": "#f2a600" };
  var INK = "#111", MUTED = "#6b6b6b", GRID = "#e8e8e8", ZERO = "#888";
  var NS = "http://www.w3.org/2000/svg";
  var ANYS = [];
  var BAL = [
    ["govern", "Govern"],
    ["estat", "Estat"]
  ];
  if (CFG.balances) {
    var tria = CFG.balances.split(",");
    BAL = BAL.filter(function (b) { return tria.indexOf(b[0]) >= 0; });
  }
  var ENF = [["CB", "Càrrega-benefici"], ["FM", "Flux monetari"]];
  var UNI = [["per_habitant", "Euros per habitant"], ["per_habitant_iph", "Euros per persona present (IPH)"],
             ["saldo_neutralitzat", "Milions d'euros"]];
  var S = { b: BAL[0][0], e: "CB", u: "per_habitant", y: null, p: "const" };
  // euros constants: multiplicador d'euros corrents de cada any a euros de la base (balanca_illes.json, "preus")
  var BASE = null, FACT = {};
  var fact = function (y) { return S.p === "const" && FACT[y] ? FACT[y] : 1; };
  var DINERS = ["ingressos", "despeses", "saldo", "neutralitzacio", "saldo_neutralitzat", "per_habitant", "per_habitant_iph"];
  var DB, ILLES;

  // ---------------------------------------------------------------- format
  var miles = function (n, d) {
    var s = Math.abs(n).toFixed(d || 0).split(".");
    return s[0].replace(/\B(?=(\d{3})+(?!\d))/g, ".") + (s[1] ? "," + s[1] : "");
  };
  var signe = function (x) { return x < 0 ? "−" : x > 0 ? "+" : ""; };
  function fmt(x, u, senseSigne) {
    if (x == null) return "–";
    if (senseSigne) return (x < 0 ? "−" : "") + miles(x) + (u === "saldo_neutralitzat" ? " M€" : " €");
    if (u === "saldo_neutralitzat") return signe(Math.round(x)) + miles(x) + " M€";
    return signe(Math.round(x)) + miles(x) + " €";
  }
  var curt = function (x) { return (x < 0 ? "−" : "") + miles(x); };
  var el = function (tag, attrs, pare) {
    var e = document.createElementNS(NS, tag);
    for (var k in attrs) e.setAttribute(k, attrs[k]);
    if (pare) pare.appendChild(e);
    return e;
  };
  function ticks(lo, hi, n) {
    var span = hi - lo || 1, pas = Math.pow(10, Math.floor(Math.log10(span / n)));
    [1, 2, 2.5, 5, 10].some(function (k) { if (span / (pas * k) <= n) { pas *= k; return true; } return false; });
    var out = [];
    for (var v = Math.floor(lo / pas) * pas; v <= hi + 1e-9; v += pas) out.push(Math.round(v * 1e6) / 1e6);
    return out;
  }

  // ---------------------------------------------------------------- controls
  function chips(id, opts, clau, fn) {
    var c = $(id);
    if (!c) return;
    opts.forEach(function (o) {
      var b = document.createElement("button");
      b.type = "button"; b.className = "chip"; b.dataset.id = o[0]; b.textContent = o[1];
      b.setAttribute("aria-pressed", S[clau] === o[0]);
      b.addEventListener("click", function () { if (b.disabled) return; S[clau] = o[0]; fn(); });
      c.appendChild(b);
    });
  }
  function marca() {
    [["ctl-bal", "b"], ["ctl-enf", "e"], ["ctl-uni", "u"], ["ctl-preus", "p"]].forEach(function (p) {
      if ($(p[0])) $(p[0]).querySelectorAll(".chip").forEach(function (x) {
        x.setAttribute("aria-pressed", x.dataset.id === S[p[1]]);
      });
    });
    var fm = $("ctl-enf") && $("ctl-enf").querySelector('.chip[data-id="FM"]');
    if (fm) fm.disabled = S.b === "estat";
  }
  // saldos de la balança triada, en euros corrents o constants
  var serie = function () {
    var d = DB.saldos[S.b + "|" + S.e] || {};
    if (S.p !== "const" || !BASE) return d;
    var out = {};
    Object.keys(d).forEach(function (y) {
      out[y] = {};
      Object.keys(d[y]).forEach(function (i) {
        var r = {}, f = fact(y);
        Object.keys(d[y][i]).forEach(function (k) { r[k] = DINERS.indexOf(k) >= 0 ? d[y][i][k] * f : d[y][i][k]; });
        out[y][i] = r;
      });
    });
    return out;
  };
  var anysDisp = function () { return Object.keys(serie()).map(Number).sort(); };

  // ---------------------------------------------------------------- què vol dir la unitat triada
  function unitat() {
    var c = $("ctl-uni");
    if (!c) return;
    var p = $("uni-expl");
    if (!p) {
      p = document.createElement("p");
      p.id = P + "uni-expl"; p.className = "fig-sub uni-expl"; p.setAttribute("aria-live", "polite");
      var ap = $("ctl-preus") || c;
      ap.parentNode.insertBefore(p, ap.nextSibling);
    }
    var d = serie(), anys = anysDisp(), y = anys[anys.length - 1], r = function (i) {
      return Math.round(100 * d[y][i].poblacio_iph / d[y][i].poblacio);
    };
    var t = {
      per_habitant: "<b>Euros per habitant:</b> el saldo de cada illa dividit per la població resident, la del padró " +
        "municipal (INE): la gent que hi viu i hi està empadronada. És la mesura habitual de les balances fiscals: " +
        "quant aporta o rep, de mitjana, cada resident.",
      per_habitant_iph: "<b>Euros per persona present:</b> el saldo de cada illa dividit per la població que hi ha de " +
        "mitjana cada dia, segons l'indicador de pressió humana (IPH) de l'Ibestat. Hi compta els turistes i els " +
        "treballadors de temporada no empadronats, i en resta els residents que són fora. El " + y + ", per cada 100 " +
        "residents hi havia de mitjana aquestes persones presents: " + ILLES.map(function (i) { return r(i) + " a " + i; })
        .join(", ").replace(/, ([^,]*)$/, " i $1") + ". On hi ha més turisme, el saldo es reparteix entre més gent i " +
        "surt més petit. Té sentit perquè molts serveis públics (sanitat, aigua, carreteres, seguretat) també els fan " +
        "servir els qui no hi viuen.",
      saldo_neutralitzat: "<b>Milions d'euros:</b> el saldo total de cada illa, sense dividir per la població. " +
        "Mallorca hi surt molt més gran perquè té molta més població; per comparar les illes entre elles, millor els " +
        "euros per habitant o per persona present."
    };
    p.innerHTML = t[S.u] + (!BASE ? "" : S.p === "const"
      ? " <b>Euros de " + BASE + ":</b> els imports de cada any es passen a preus de " + BASE + " amb el deflactor del PIB " +
        "d'Espanya (INE), perquè es puguin comparar entre anys sense l'efecte de la inflació."
      : " <b>Euros corrents:</b> els imports de cada any, tal com surten a les liquidacions, sense corregir la inflació.");
  }

  // ---------------------------------------------------------------- gràfic d'evolució
  function dibuixa() {
    if (S.b === "estat") S.e = "CB";
    marca();
    unitat();
    var cont = $("evol");
    var vell = cont.querySelector("svg"); if (vell) vell.remove();
    var W = Math.max(320, Math.min(740, cont.clientWidth || 740)), H = W < 500 ? 320 : 380, mL = W < 500 ? 44 : 56,
        mR = W < 500 ? 78 : 92, mT = 14, mB = 30;
    var d = serie(), u = S.u, anys = anysDisp();
    var vals = [];
    anys.forEach(function (y) { ILLES.forEach(function (i) { vals.push(d[y][i][u]); }); });
    var lo = Math.min(0, Math.min.apply(null, vals)), hi = Math.max(0, Math.max.apply(null, vals));
    var tk = ticks(lo, hi, 6); lo = Math.min(lo, tk[0]); hi = Math.max(hi, tk[tk.length - 1]);
    var x = function (y) { return mL + (y - ANYS[0] + 0.5) / ANYS.length * (W - mL - mR); };
    var Y = function (v) { return mT + (H - mT - mB) * (1 - (v - lo) / (hi - lo)); };
    var svg = el("svg", { viewBox: "0 0 " + W + " " + H, width: W, height: H, role: "img",
                          "aria-label": "Saldo fiscal de cada illa per any. Les dades són a la taula de sota." });
    cont.insertBefore(svg, cont.firstChild);
    // anys sense dades: una banda grisa amb el rètol a dalt
    var pas = (W - mL - mR) / ANYS.length, trams = [], t = null;
    ANYS.forEach(function (y) {
      if (anys.indexOf(y) < 0) { if (t) t[1] = y; else trams.push(t = [y, y]); } else t = null;
    });
    trams.forEach(function (r) {
      var x0 = x(r[0]) - pas / 2, x1 = x(r[1]) + pas / 2;
      el("rect", { x: x0, y: mT, width: x1 - x0, height: H - mT - mB, fill: "#f5f5f3" }, svg);
      var llarg = r[1] - r[0] >= 3 && W >= 500;
      el("text", { x: (x0 + x1) / 2, y: mT + 14, "text-anchor": "middle", "font-size": 10.5, fill: MUTED }, svg)
        .textContent = llarg && S.b === "estat" ? "Sense dades: amb l'Estat només hi ha 2021 i 2022" : "sense dades";
    });
    tk.forEach(function (g) {
      el("line", { x1: mL, x2: W - mR, y1: Y(g), y2: Y(g), stroke: g === 0 ? ZERO : GRID, "stroke-width": 1 }, svg);
      el("text", { x: mL - 6, y: Y(g) + 4, "text-anchor": "end", "font-size": 10.5, fill: MUTED }, svg).textContent = curt(g);
    });
    ANYS.forEach(function (y) {
      el("text", { x: x(y), y: H - 9, "text-anchor": "middle", "font-size": 11, fill: anys.indexOf(y) < 0 ? "#bbb" : "#333" }, svg)
        .textContent = W < 600 ? "'" + String(y).slice(2) : y;
    });
    var guia = el("line", { y1: mT, y2: H - mB, stroke: "#bbb", "stroke-width": 1, opacity: 0 }, svg);
    // línies i punts
    var finals = [];
    ILLES.forEach(function (i) {
      var pts = anys.map(function (y) { return [x(y), Y(d[y][i][u])]; });
      el("path", { d: "M" + pts.map(function (p) { return p.join(","); }).join("L"), fill: "none", stroke: COL[i],
                   "stroke-width": 2, "stroke-linejoin": "round" }, svg);
      pts.forEach(function (p) {
        el("circle", { cx: p[0], cy: p[1], r: 4, fill: COL[i], stroke: "#fff", "stroke-width": 2 }, svg);
      });
      finals.push({ i: i, y: pts[pts.length - 1][1], x: pts[pts.length - 1][0] });
    });
    // etiquetes directes al final, separades com a mínim 14 px
    finals.sort(function (a, b) { return a.y - b.y; });
    for (var k = 1; k < finals.length; k++) if (finals[k].y - finals[k - 1].y < 14) finals[k].y = finals[k - 1].y + 14;
    var exces = finals[finals.length - 1].y - (H - mB);
    if (exces > 0) finals.forEach(function (f) { f.y -= exces; });
    finals.forEach(function (f) {
      el("text", { x: f.x + 10, y: f.y + 4, "font-size": 11.5, "font-weight": 600, fill: INK }, svg).textContent = f.i;
    });
    // hover: guia vertical i tooltip de l'any
    var tip = cont.querySelector(".tip");
    var zona = el("rect", { x: mL, y: mT, width: W - mL - mR, height: H - mT - mB, fill: "transparent" }, svg);
    function mostra(ev) {
      var r = svg.getBoundingClientRect(), px = (ev.clientX - r.left) / r.width * W;
      var y = anys.reduce(function (b, a) { return Math.abs(x(a) - px) < Math.abs(x(b) - px) ? a : b; });
      guia.setAttribute("x1", x(y)); guia.setAttribute("x2", x(y)); guia.setAttribute("opacity", 1);
      var files = ILLES.map(function (i) { return [i, d[y][i][u]]; }).sort(function (a, b) { return b[1] - a[1]; });
      tip.innerHTML = "<b>" + y + "</b><br>" + files.map(function (f) {
        return "<span style='display:inline-block;width:8px;height:8px;background:" + COL[f[0]] + ";margin-right:5px'></span>" +
          f[0] + ": <b>" + fmt(f[1], u) + "</b>";
      }).join("<br>");
      var cr = cont.getBoundingClientRect();
      var lx = ev.clientX - cr.left + 14, ly = ev.clientY - cr.top - 10;
      if (lx > cr.width - 200) lx = ev.clientX - cr.left - 200;
      tip.style.left = lx + "px"; tip.style.top = ly + "px"; tip.style.opacity = 1;
    }
    zona.addEventListener("mousemove", mostra);
    zona.addEventListener("click", function (ev) { mostra(ev); });
    zona.addEventListener("mouseleave", function () { tip.style.opacity = 0; guia.setAttribute("opacity", 0); });
    textos();
    taulaSerie();
    detall();
  }

  function textos() {
    var amb = { govern: "el Govern de les Illes Balears", estat: "l'Estat" }[S.b];
    $("evol-titol").textContent = "Saldo fiscal de cada illa amb " + amb;
    var sub = {
      govern: "El que cada illa rep del Govern de les Illes Balears menys el que hi aporta. Els doblers que el Govern dona als consells insulars i als ajuntaments compten a l'illa de l'entitat que els rep. El superàvit o el dèficit del Govern es reparteix per població, de manera que les quatre illes sumen zero: positiu, l'illa rep més del que aporta.",
      estat: "El que cada illa rep de l'Administració central (Estat, Seguretat Social i finançament autonòmic i local) menys el que hi aporta, un cop repartit per població el dèficit de l'Estat. Zero és la mitjana de les comunitats de règim comú. No hi entra la despesa que no es pot repartir per illa (vegeu la nota)."
    };
    $("evol-sub").textContent = sub[S.b];
    if (S.b === "estat") {
      $("evol-nota").textContent = "Les illes no inclouen la despesa de l'Estat a les Balears que no es pot repartir per illa, perquè " +
        "no es publica on s'executa: fons europeus, inversió d'ENAIRE i Aena i carreteres (" +
        anysDisp().map(function (y) { return fmt(noRepartit(y).total * fact(y), "saldo_neutralitzat", true) + " el " + y; }).join(" i ") +
        (S.p === "const" && BASE ? ", en euros de " + BASE : "") +
        "). Per això la suma de les quatre illes surt per davall del saldo del conjunt de les Balears.";
      return;
    }
    $("evol-nota").textContent = "";
  }

  // Estat: despesa (o ingrés) de les Balears que no es reparteix per illa, per partides (M€)
  var NOM_NR = { fons_europeus: "Fons europeus", enaire_aena: "Inversió d'ENAIRE i Aena (aeroports i navegació aèria)",
    carreteres: "Carreteres (programes 453B i 453C)" };
  function noRepartit(y) {
    var qq = DB.qualitat["estat|" + y] || {}, parts = [];
    Object.keys(qq).forEach(function (k) {
      var m = k.match(/^no_repartit_(ingres|despesa)_(.+)$/);
      if (m) parts.push([m[1], NOM_NR[m[2]] || m[2], qq[k]]);
    });
    return { parts: parts.sort(function (a, b) { return b[2] - a[2]; }),
      total: (qq.no_repartit_despeses || 0) - (qq.no_repartit_ingressos || 0) };
  }

  function taulaSerie() {
    var d = serie(), u = S.u, anys = anysDisp();
    var h = "<thead><tr><th>Any</th>" + ILLES.map(function (i) { return "<th class='num'>" + i + "</th>"; }).join("") + "</tr></thead><tbody>";
    anys.forEach(function (y) {
      h += "<tr><td>" + y + "</td>" + ILLES.map(function (i) { return "<td class='num'>" + fmt(d[y][i][u], u) + "</td>"; }).join("") + "</tr>";
    });
    $("taula-evol").innerHTML = h + "</tbody>";
  }

  // ---------------------------------------------------------------- detall d'un any
  function detall() {
    var anys = anysDisp();
    if (S.y == null || anys.indexOf(S.y) < 0) S.y = anys[anys.length - 1];
    var c = $("ctl-any");
    c.querySelectorAll(".chip").forEach(function (b) { b.remove(); });
    anys.forEach(function (y) {
      var b = document.createElement("button");
      b.type = "button"; b.className = "chip"; b.textContent = y; b.setAttribute("aria-pressed", y === S.y);
      b.addEventListener("click", function () { S.y = y; detall(); });
      c.appendChild(b);
    });
    var perHab = S.u !== "saldo_neutralitzat";
    // s i el detall, en euros corrents; cel() els passa a constants amb el factor de l'any
    var s = (DB.saldos[S.b + "|" + S.e] || {})[S.y], files = DB.detall[S.b + "|" + S.e + "|" + S.y], fy = fact(S.y);
    var den = function (k) { var i = ILLES[k]; return perHab ? (S.u === "per_habitant_iph" ? s[i].poblacio_iph : s[i].poblacio) / 1e6 : 1; };
    var v = function (x, k) { return x * fy / den(k); };
    var cel = function (x, k, b, ss) { return "<td class='num'>" + (b ? "<b>" : "") + fmt(v(x, k), perHab ? "eur" : "saldo_neutralitzat", ss) + (b ? "</b>" : "") + "</td>"; };
    var h = "<thead><tr><th></th>" + ILLES.map(function (i) { return "<th class='num'>" + i + "</th>"; }).join("") + "</tr></thead><tbody>";
    [["ingrés", "Ingressos que paga l'illa", "ingressos"], ["despesa", "Despesa que rep l'illa", "despeses"]].forEach(function (t) {
      h += "<tr class='cap-bloc'><td><b>" + t[1] + "</b></td>" + ILLES.map(function (i, k) { return cel(s[i][t[2]], k, true, true); }).join("") + "</tr>";
      files.filter(function (f) { return f[0] === t[0]; }).sort(function (a, b) {
        return b[3].reduce(function (p, q) { return p + q; }) - a[3].reduce(function (p, q) { return p + q; });
      }).forEach(function (f) {
        h += "<tr class='petit'><td title='" + f[2].replace(/'/g, "’") + "'>" + f[1] + "</td>" + f[3].map(function (x, k) { return cel(x, k, false, true); }).join("") + "</tr>";
      });
    });
    h += "<tr><td>Saldo (despesa − ingressos)</td>" + ILLES.map(function (i, k) { return cel(s[i].saldo, k); }).join("") + "</tr>";
    h += "<tr><td>Neutralització " + (S.b === "estat" ? "(dèficit de l'Estat, per població)" : "(superàvit o dèficit, per població)") + "</td>" +
      ILLES.map(function (i, k) { return cel(s[i].neutralitzacio, k); }).join("") + "</tr>";
    h += "<tr class='cap-bloc'><td><b>Saldo neutralitzat</b></td>" + ILLES.map(function (i, k) { return cel(s[i].saldo_neutralitzat, k, true); }).join("") + "</tr>";
    if (S.b === "estat") {
      var nr = noRepartit(S.y), pobIB = ILLES.reduce(function (p, i) { return p + s[i].poblacio; }, 0) / 1e6;
      var cNR = function (x, b) {
        return "<td class='num' colspan='" + ILLES.length + "'>" + (b ? "<b>" : "") + fmt((perHab ? x / pobIB : x) * fy, perHab ? "eur" : "saldo_neutralitzat", true) +
          (perHab ? " per habitant de les Balears" : "") + (b ? "</b>" : "") + "</td>";
      };
      h += "<tr class='cap-bloc'><td><b>No repartit per illa</b>: despesa a les Balears sense dades per illa</td>" + cNR(nr.total, true) + "</tr>";
      nr.parts.forEach(function (x) { h += "<tr class='petit'><td>" + x[1] + "</td>" + cNR(x[0] === "ingres" ? -x[2] : x[2]) + "</tr>"; });
    }
    $("taula-detall").innerHTML = h + "</tbody>";
    $("detall-titol").textContent = "D'on surt el saldo, " + S.y;
    var pr = S.p === "const" && BASE ? " de " + BASE : " corrents";
    $("detall-sub").textContent = (perHab ? "Euros" + pr + (S.u === "per_habitant_iph" ? " per persona present (IPH)" : " per habitant") : "Milions d'euros" + pr) +
      ". " + BAL.filter(function (b) { return b[0] === S.b; })[0][1] + ", " + ENF.filter(function (x) { return x[0] === S.e; })[0][1].toLowerCase() +
      ". Passa el ratolí per damunt d'un concepte per veure com es reparteix entre illes.";
  }

  fetch(DADES).then(function (r) { return r.json(); }).then(function (d) {
    DB = d; ILLES = d.illes;
    // eix d'anys: del primer al darrer any amb dades de les balances que es poden triar
    var tots = [];
    BAL.forEach(function (b) { ENF.forEach(function (e) { tots = tots.concat(Object.keys(d.saldos[b[0] + "|" + e[0]] || {}).map(Number)); }); });
    for (var a = Math.min.apply(null, tots); a <= Math.max.apply(null, tots); a++) ANYS.push(a);
    if (BAL.length > 1) chips("ctl-bal", BAL, "b", dibuixa); else if ($("ctl-bal")) $("ctl-bal").style.display = "none";
    if (BAL.length === 1 && BAL[0][0] === "estat") { if ($("ctl-enf")) $("ctl-enf").style.display = "none"; }
    else chips("ctl-enf", ENF, "e", dibuixa);
    chips("ctl-uni", UNI, "u", dibuixa);
    if (d.preus && $("ctl-uni")) {
      BASE = d.preus.base; FACT = d.preus.factor;
      var cp = document.createElement("div");
      cp.className = "controls"; cp.id = P + "ctl-preus"; cp.setAttribute("role", "group"); cp.setAttribute("aria-label", "Preus");
      cp.innerHTML = "<span class='lbl'>Preus</span>";
      $("ctl-uni").parentNode.insertBefore(cp, $("ctl-uni").nextSibling);
      chips("ctl-preus", [["const", "Euros de " + BASE], ["corr", "Euros corrents"]], "p", dibuixa);
    }
    $("llegenda").innerHTML = ILLES.map(function (i) {
      return "<span><svg width='26' height='10' aria-hidden='true'><line x1='1' y1='5' x2='25' y2='5' stroke='" + COL[i] +
        "' stroke-width='2'/><circle cx='13' cy='5' r='4' fill='" + COL[i] + "' stroke='#fff' stroke-width='2'/></svg> " + i + "</span>";
    }).join("");
    dibuixa();
    var amplada = $("evol").clientWidth, espera;
    window.addEventListener("resize", function () {
      clearTimeout(espera);
      espera = setTimeout(function () {
        var w = $("evol").clientWidth;
        if (w !== amplada) { amplada = w; dibuixa(); }
      }, 150);
    });
  });
})();
