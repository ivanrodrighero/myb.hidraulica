/* Steel Wall: dois módulos que formam o shaft. O módulo apontado sai do conjunto e volta quando o ponteiro sai. */
(function () {
  "use strict";
  var H = window.HL;
  if (!H) return;

  // Medidas do desenho (unidades de cena): largura em x, profundidade em y, altura em z.
  var D = 20, POST = 3.4;
  var MODS = [
    { x0: 0, x1: 46, h: 84, panels: [[6, 24], [44, 62]], rails: [0, 70], pipes: [[14, 78, "q"], [28, 78, "f"]], out: [-16, 0], nome: "Módulo menor retirado" },
    { x0: 47, x1: 80, h: 122, panels: [[30, 46], [64, 80]], rails: [0, 96, 112], pipes: [[56, 104, "q"], [66, 92, "f"]], out: [18, 0], nome: "Módulo maior retirado" }
  ];

  function mount(stage, read) {
    var svg = H.mk("svg", { viewBox: "0 0 400 320", "aria-hidden": "true" }, stage);
    var C = H.Cam(45, 0.5, 2.12);
    H.fit(C, [[-16, 0, 0], [98, D, 0], [98, 0, 0], [-16, D, 0], [98, 0, 122], [47, 0, 122]], 200, 164);
    var P = H.proj(C), front = H.facing(C), bag = H.disposer();

    function box(g, x0, y0, x1, y1, z0, z1, cls) {
      var r = H.rings(x0, y0, x1, y1, 0.7, 0.6);
      var s = H.solid(g);
      H.put(s, H.prism(P, front, r[0], r[1], z0, z1));
      if (cls) s.sil.classList.add(cls);
      return s;
    }

    var mods = MODS.map(function (m) {
      var g = H.mk("g", {}, svg), key = [];
      var a = m.x0, b = m.x1, p = POST;
      // fundo: montantes e travessas de trás
      box(g, a, 0, a + p, p, 0, m.h);
      m.rails.forEach(function (z) { box(g, a + p, 0.6, b - p, 2.2, z, z + 5); });
      box(g, b - p, 0, b, p, 0, m.h);
      // laterais
      m.rails.forEach(function (z) { box(g, a + 0.8, p, a + 2.6, D - p, z, z + 5); });
      // tubos, no meio da profundidade
      m.pipes.forEach(function (t) {
        var c = H.circ(1.5, 14).map(function (q) { return { u: q.u + t[0], v: q.v + D / 2, nu: q.nu, nv: q.nv }; });
        var i = H.circ(0.9, 14).map(function (q) { return { u: q.u + t[0], v: q.v + D / 2, nu: q.nu, nv: q.nv }; });
        var tubo = H.solid(g);
        H.put(tubo, H.prism(P, front, c, i, 5, t[1]));
        tubo.g.classList.add("tubo-" + t[2]);
      });
      m.rails.forEach(function (z) { box(g, b - 2.6, p, b - 0.8, D - p, z, z + 5); });
      // frente: montantes, travessa de piso e painéis
      box(g, a, D - p, a + p, D, 0, m.h);
      m.rails.forEach(function (z) { box(g, a + p, D - 2.2, b - p, D - 0.6, z, z + 5); });
      m.panels.forEach(function (z) { key.push(box(g, a + p, D - 1.6, b - p, D - 0.4, z[0], z[1])); });
      box(g, b - p, D - p, b, D, 0, m.h);
      return { m: m, g: g, key: key, t: H.tween(0) };
    });

    // áreas de toque fixas: comparam com a posição de repouso, nunca com a peça em movimento
    var mid = (P(46.5, D, 40)[0] + P(46.5, 0, 40)[0]) / 2;
    var L = P(-6, D, 0)[0], R = P(86, 0, 0)[0];

    var B = H.register(stage, function (_dt, now) {
      var moving = false;
      mods.forEach(function (o) {
        var v = H.tval(o.t, now), p0 = P(0, 0, 0), p1 = P(o.m.out[0] * v, o.m.out[1] * v, 0);
        o.g.setAttribute("transform", "translate(" + H.r2(p1[0] - p0[0]) + " " + H.r2(p1[1] - p0[1]) + ")");
        if (!H.tdone(o.t, now)) moving = true;
      });
      return moving;
    });
    bag.add(B.unregister);

    var act = null;
    function set(a) {
      if (a === act) return;
      act = a;
      var now = performance.now();
      mods.forEach(function (o, i) {
        H.tset(o.t, i === a ? 1 : 0, now, 0);
        o.key.forEach(function (s, k) { s.sil.classList.toggle("hi", a < 0 ? (i === 1 && k === 1) : i === a); });
      });
      read.textContent = a < 0 ? "Shaft montado, do piso ao teto" : MODS[a].nome;
      B.wake();
    }
    set(-1);
    bag.add(H.pointer(stage, {
      move: function (p) { set(p[0] < L - 10 || p[0] > R + 10 ? -1 : p[0] < mid ? 0 : 1); },
      leave: function () { set(-1); }
    }));
    return set;
  }

  H.inject(document);
  document.querySelectorAll("[data-steel-wall]").forEach(function (fig) {
    var set = mount(fig.querySelector("[data-hairline]"), fig.querySelector("[data-read]"));
    fig.querySelectorAll("button[data-mod]").forEach(function (b) {
      b.addEventListener("click", function () {
        set(Number(b.dataset.mod));
        fig.querySelectorAll("button[data-mod]").forEach(function (o) { o.setAttribute("aria-pressed", String(o === b)); });
      });
    });
  });
})();
