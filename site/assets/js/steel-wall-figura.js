/* Steel Wall: o módulo menor fica no piso e o maior encaixa por cima, até o teto. Separar os dois mostra os pinos do encaixe. */
(function () {
  "use strict";
  var H = window.HL;
  if (!H) return;

  // Medidas do desenho (unidades de cena): largura em x, profundidade em y, altura em z.
  var W = 46, D = 20, POST = 3.6, PINO = 9, ABRE = 20;
  var BAIXO = 62, ALTO = 104, TETO = BAIXO + ALTO + 5;
  var MODS = [
    { z: 0, h: BAIXO, rails: [0], panels: [[8, 24], [40, 56]], pipes: [[14, 5, 62, "q"], [32, 5, 62, "f"]], nome: "Módulo menor, apoiado no piso" },
    { z: BAIXO, h: ALTO, rails: [1, 78, 96], panels: [[20, 36], [52, 68]], pipes: [[14, 0, 90, "q"], [32, 0, 76, "f"]], nome: "Módulo maior, encaixado em cima e fixado até o teto" }
  ];

  function mount(stage, read) {
    var svg = H.mk("svg", { viewBox: "0 0 400 320", "aria-hidden": "true" }, stage);
    var C = H.Cam(45, 0.5, 1.4);
    H.fit(C, [[-14, D + 10, -3], [W + 14, D + 10, -3], [W + 14, -10, -3], [-14, -10, TETO + ABRE + 3], [W + 14, -10, TETO + ABRE + 3]], 200, 162);
    var P = H.proj(C), front = H.facing(C), bag = H.disposer();

    function box(g, x0, y0, x1, y1, z0, z1, r) {
      var k = H.rings(x0, y0, x1, y1, r || 0.7, 0.6), s = H.solid(g);
      H.put(s, H.prism(P, front, k[0], k[1], z0, z1));
      return s;
    }
    var laje = function (g, z) { return box(g, -14, -10, W + 14, D + 10, z, z + 3, 2); };

    laje(H.mk("g", { class: "laje" }, svg), -3);

    var mods = MODS.map(function (m, n) {
      var g = H.mk("g", {}, svg), key = [], z = m.z, t = z + m.h, p = POST;
      var posts = [[0, 0], [W - p, 0], [0, D - p], [W - p, D - p]];
      function post(i) {
        var a = posts[i];
        box(g, a[0], a[1], a[0] + p, a[1] + p, z, t);
        // pino: no menor entra nos montantes do maior; no maior regula até o teto
        box(g, a[0] + 0.8, a[1] + 0.8, a[0] + p - 0.8, a[1] + p - 0.8, t, t + (n ? 5 : PINO), 0.4);
      }
      post(0);
      m.rails.forEach(function (r) { box(g, p, 0.6, W - p, 2.2, z + r, z + r + 5); });
      post(1);
      m.rails.forEach(function (r) { box(g, 0.8, p, 2.6, D - p, z + r, z + r + 5); });
      m.pipes.forEach(function (c) {
        var anel = function (raio) { return H.circ(raio, 14).map(function (q) { return { u: q.u + c[0], v: q.v + D / 2, nu: q.nu, nv: q.nv }; }); };
        var tubo = H.solid(g);
        H.put(tubo, H.prism(P, front, anel(1.5), anel(0.9), z + c[1], z + c[2]));
        tubo.g.classList.add("tubo-" + c[3]);
      });
      m.rails.forEach(function (r) { box(g, W - 2.6, p, W - 0.8, D - p, z + r, z + r + 5); });
      post(2);
      m.rails.forEach(function (r) { box(g, p, D - 2.2, W - p, D - 0.6, z + r, z + r + 5); });
      m.panels.forEach(function (k) { key.push(box(g, p, D - 1.6, W - p, D - 0.4, z + k[0], z + k[1])); });
      post(3);
      if (n) laje(H.mk("g", { class: "laje" }, g), TETO);
      return { g: g, key: key };
    });

    var gap = H.tween(0), dy = P(0, 0, ABRE)[1] - P(0, 0, 0)[1];
    // área de toque fixa: a emenda na posição montada
    var emenda = P(W / 2, D / 2, BAIXO)[1], esq = P(-14, D + 10, 0)[0], dir = P(W + 14, -10, 0)[0];

    var B = H.register(stage, function (_dt, now) {
      mods[1].g.setAttribute("transform", "translate(0 " + H.r2(dy * H.tval(gap, now)) + ")");
      return !H.tdone(gap, now);
    });
    bag.add(B.unregister);

    /** aberto: módulos separados; destaque: índice do módulo em destaque ou -1 */
    function set(aberto, destaque) {
      H.tset(gap, aberto ? 1 : 0, performance.now(), 0);
      mods.forEach(function (o, i) { o.key.forEach(function (s) { s.sil.classList.toggle("hi", i === destaque); }); });
      read.textContent = destaque >= 0 ? MODS[destaque].nome : aberto ? "Os pinos do menor entram nos montantes do maior" : "Montado, do piso ao teto";
      B.wake();
    }
    var fixo = false;
    set(false, -1);
    bag.add(H.pointer(stage, {
      move: function (p) { if (p[0] < esq || p[0] > dir) set(fixo, -1); else set(fixo, p[1] > emenda ? 0 : 1); },
      leave: function () { set(fixo, -1); }
    }));
    return function (aberto) { fixo = aberto; set(aberto, -1); };
  }

  H.inject(document);
  document.querySelectorAll("[data-steel-wall]").forEach(function (fig) {
    var set = mount(fig.querySelector("[data-hairline]"), fig.querySelector("[data-read]"));
    var bts = fig.querySelectorAll("button[data-aberto]");
    bts.forEach(function (b) {
      b.addEventListener("click", function () {
        set(b.dataset.aberto === "1");
        bts.forEach(function (o) { o.setAttribute("aria-pressed", String(o === b)); });
      });
    });
  });
})();
