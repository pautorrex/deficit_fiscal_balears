/* Interacció dels gràfics que ja vénen dibuixats a la pàgina (SVG estàtic):
   - .grafic.linies: guia vertical i quadre amb el valor de cada sèrie de l'any més proper;
     la llegenda ressalta una sèrie.
   - .barres-illes: quadre amb les xifres de cada illa i ressaltat de la barra.
   Si aquest fitxer no carrega, els gràfics es continuen veient igual. */
(function () {
  "use strict";
  var NS = "http://www.w3.org/2000/svg";

  function fmt(v) {
    var r = Math.round(v);
    return (r > 0 ? "+" : r < 0 ? "−" : "") + String(Math.abs(r)).replace(/\B(?=(\d{3})+(?!\d))/g, ".");
  }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }

  // Quadre de valors, dins el contenidor (position:relative), sense sortir-ne pels costats
  function mostraTip(cont, ev, html) {
    var t = cont.querySelector(".tip");
    t.innerHTML = html;
    var r = cont.getBoundingClientRect(), w = t.offsetWidth;
    var x = ev.clientX - r.left + 14, y = ev.clientY - r.top + 14;
    if (x + w > r.width) x = ev.clientX - r.left - w - 14;
    if (x < 0) x = Math.max(0, Math.min(r.width - w, ev.clientX - r.left - w / 2));
    t.style.left = x + "px"; t.style.top = y + "px"; t.style.opacity = 1;
  }
  function amagaTip(cont) { var t = cont.querySelector(".tip"); if (t) t.style.opacity = 0; }

  // En pantalla tàctil el quadre queda obert fins que es toca fora del gràfic
  var oberts = [];
  document.addEventListener("pointerdown", function (ev) {
    oberts.forEach(function (o) { if (!o.cont.contains(ev.target)) o.tanca(); });
  });

  function ressalta(cont, nom) {
    cont.querySelectorAll("[data-serie]").forEach(function (e) {
      e.style.opacity = nom && e.getAttribute("data-serie") !== nom ? 0.18 : "";
    });
  }

  function linies(cont) {
    var d = JSON.parse(cont.getAttribute("data-dades"));
    var anys = d.anys, a0 = anys[0], a1 = anys[anys.length - 1];
    var unitat = cont.getAttribute("data-unitat") || "euros de 2025 per habitant";

    function tanca() {
      amagaTip(cont);
      cont.querySelectorAll("line.guia").forEach(function (g) { g.style.opacity = 0; });
      cont.querySelectorAll("circle[data-any]").forEach(function (c) { c.setAttribute("r", c.getAttribute("data-r")); });
    }
    oberts.push({ cont: cont, tanca: tanca });

    cont.querySelectorAll("svg").forEach(function (svg) {
      var W = +svg.dataset.w, H = +svg.dataset.h, mL = +svg.dataset.ml, mR = +svg.dataset.mr,
          mT = +svg.dataset.mt, mB = +svg.dataset.mb;
      var x = function (a) { return mL + (a - a0) / (a1 - a0) * (W - mL - mR); };
      svg.querySelectorAll("circle[data-any]").forEach(function (c) { c.setAttribute("data-r", c.getAttribute("r")); });

      var guia = document.createElementNS(NS, "line");
      guia.setAttribute("class", "guia");
      guia.setAttribute("y1", mT); guia.setAttribute("y2", H - mB);
      guia.setAttribute("stroke", "#9a9a9a"); guia.setAttribute("stroke-width", 1);
      guia.style.opacity = 0;
      svg.insertBefore(guia, svg.querySelector("path"));

      // Zona sensible: tota l'àrea del gràfic, per damunt de les línies
      var fons = document.createElementNS(NS, "rect");
      fons.setAttribute("x", mL - 12); fons.setAttribute("y", 0);
      fons.setAttribute("width", W - mL - mR + 24); fons.setAttribute("height", H);
      fons.setAttribute("fill", "transparent");
      fons.style.cursor = "crosshair";
      svg.appendChild(fons);
      svg.style.touchAction = "pan-y";

      function mostra(ev) {
        var r = svg.getBoundingClientRect(), px = (ev.clientX - r.left) / r.width * W;
        var i = Math.max(0, Math.min(anys.length - 1, Math.round((px - mL) / (W - mL - mR) * (a1 - a0))));
        var a = anys[i], gx = x(a);
        guia.setAttribute("x1", gx); guia.setAttribute("x2", gx); guia.style.opacity = 1;
        svg.querySelectorAll("circle[data-any]").forEach(function (c) {
          var r0 = +c.getAttribute("data-r");
          c.setAttribute("r", +c.getAttribute("data-any") === a ? r0 + 2 : r0);
        });
        var files = d.series.map(function (s) { return { nom: s.nom, color: s.color, v: s.v[i] }; })
          .sort(function (p, q) { return q.v - p.v; });
        mostraTip(cont, ev,
          '<div class="tip-cap"><b>' + a + "</b> · " + esc(unitat) + "</div>" +
          files.map(function (f) {
            return '<div class="tip-fila"><span><i style="background:' + f.color + '"></i>' + esc(f.nom) +
              "</span><b>" + fmt(f.v) + "</b></div>";
          }).join(""));
      }
      fons.addEventListener("pointermove", mostra);
      fons.addEventListener("pointerdown", mostra);
      fons.addEventListener("pointerleave", function (ev) { if (ev.pointerType === "mouse") tanca(); });
    });

    // Llegenda: passar-hi per damunt (o tocar-la) ressalta la sèrie
    var fig = cont.closest("figure");
    var lleg = fig && fig.querySelector(".llegenda-f2");
    if (lleg) {
      var fix = null;
      lleg.querySelectorAll("span").forEach(function (sp) {
        var nom = sp.textContent.trim();
        sp.setAttribute("tabindex", "0");
        sp.setAttribute("role", "button");
        sp.style.cursor = "pointer";
        sp.addEventListener("mouseenter", function () { ressalta(cont, nom); });
        sp.addEventListener("mouseleave", function () { ressalta(cont, fix); });
        sp.addEventListener("focus", function () { ressalta(cont, nom); });
        sp.addEventListener("blur", function () { ressalta(cont, fix); });
        sp.addEventListener("click", function () {
          fix = fix === nom ? null : nom;
          lleg.querySelectorAll("span").forEach(function (o) { o.setAttribute("aria-pressed", o === sp && fix ? "true" : "false"); });
          ressalta(cont, fix);
        });
      });
    }
  }

  function barres(cont) {
    var d = JSON.parse(cont.getAttribute("data-dades"));
    var files = cont.querySelectorAll(".rank-row[data-illa]");
    function tanca() { amagaTip(cont); files.forEach(function (f) { f.style.opacity = ""; }); }
    oberts.push({ cont: cont, tanca: tanca });
    files.forEach(function (fila) {
      var illa = fila.getAttribute("data-illa");
      fila.style.touchAction = "pan-y";
      function mostra(ev) {
        files.forEach(function (f) { f.style.opacity = f === fila ? "" : 0.35; });
        mostraTip(cont, ev,
          '<div class="tip-cap"><b>' + esc(illa) + "</b> · " + esc(d.unitat) + "</div>" +
          d.anys.map(function (a, i) {
            return '<div class="tip-fila"><span>' + a + "</span><b>" + fmt(d.illes[illa][i]) + " €</b></div>";
          }).join("") + (d.nota ? '<div class="tip-nota">' + esc(d.nota) + "</div>" : ""));
      }
      fila.addEventListener("pointermove", mostra);
      fila.addEventListener("pointerdown", mostra);
      fila.addEventListener("pointerleave", function (ev) { if (ev.pointerType === "mouse") tanca(); });
    });
  }

  document.querySelectorAll(".grafic.linies[data-dades]").forEach(linies);
  document.querySelectorAll(".barres-illes[data-dades]").forEach(barres);
})();
