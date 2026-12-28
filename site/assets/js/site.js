(function () {
  "use strict";
  var WA = "5511988200543";

  // Mobile menu
  var nav = document.getElementById("nav");
  var toggle = document.querySelector(".menu-toggle");
  if (toggle && nav) {
    var menu = function (open) {
      nav.toggleAttribute("data-open", open);
      toggle.setAttribute("aria-expanded", String(open));
      toggle.setAttribute("aria-label", open ? "Fechar menu" : "Abrir menu");
    };
    toggle.addEventListener("click", function () { menu(!nav.hasAttribute("data-open")); });
    document.addEventListener("keydown", function (ev) {
      if (ev.key === "Escape" && !ev.defaultPrevented && nav.hasAttribute("data-open")) { menu(false); toggle.focus(); }
    });
    document.addEventListener("click", function (ev) {
      if (nav.hasAttribute("data-open") && !nav.contains(ev.target) && !toggle.contains(ev.target)) { menu(false); }
    });
  }

  // Barra fixa do celular: some enquanto os mesmos botões já estão na tela
  var barra = document.querySelector(".acao-fixa");
  var acoes = document.querySelectorAll(".hero-actions, .cta-band .actions");
  if (barra && acoes.length && "IntersectionObserver" in window) {
    var visiveis = new Set();
    var olho = new IntersectionObserver(function (es) {
      es.forEach(function (x) { if (x.isIntersecting) { visiveis.add(x.target); } else { visiveis.delete(x.target); } });
      barra.classList.toggle("oculta", visiveis.size > 0);
    });
    acoes.forEach(function (a) { olho.observe(a); });
  }

  // Parede interativa: botão ou peça do desenho escolhe o kit
  var parede = document.getElementById("parede");
  if (parede) {
    var mostrar = function (id) {
      parede.querySelectorAll(".picker button").forEach(function (b) { b.setAttribute("aria-pressed", String(b.dataset.kit === id)); });
      parede.querySelectorAll(".kit").forEach(function (g) { g.classList.toggle("on", g.dataset.kit === id); });
      parede.querySelectorAll("[data-info]").forEach(function (a) { a.hidden = a.dataset.info !== id; });
    };
    parede.addEventListener("click", function (ev) {
      var alvo = ev.target.closest("[data-kit]");
      if (alvo) { mostrar(alvo.dataset.kit); }
    });
  }

  // Segments dropdown
  document.querySelectorAll(".nav-group").forEach(function (group) {
    var btn = group.querySelector("button");
    function set(open) {
      if (open) { group.setAttribute("data-open", ""); } else { group.removeAttribute("data-open"); }
      btn.setAttribute("aria-expanded", String(open));
    }
    btn.addEventListener("click", function (ev) {
      ev.stopPropagation();
      set(!group.hasAttribute("data-open"));
    });
    group.addEventListener("keydown", function (ev) {
      if (ev.key === "Escape" && group.hasAttribute("data-open")) { ev.preventDefault(); set(false); btn.focus(); }
    });
    document.addEventListener("click", function (ev) {
      if (!group.contains(ev.target)) { set(false); }
    });
  });

  // Contact form: validate, then open WhatsApp with the message composed
  var form = document.getElementById("form-contato");
  if (form) {
    var status = document.getElementById("f-status");
    var rules = [
      ["f-nome", "e-nome", function (v) { return v.trim().length >= 2 || "Informe seu nome."; }],
      ["f-empresa", "e-empresa", function (v) { return v.trim().length >= 2 || "Informe a empresa."; }],
      ["f-tel", "e-tel", function (v) { return v.replace(/\D/g, "").length >= 10 || "Informe um WhatsApp com DDD."; }],
      ["f-email", "e-email", function (v) { return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v.trim()) || "Informe um e-mail válido."; }]
    ];
    function check(rule) {
      var input = document.getElementById(rule[0]);
      var err = document.getElementById(rule[1]);
      var res = rule[2](input.value);
      var ok = res === true;
      input.setAttribute("aria-invalid", ok ? "false" : "true");
      input.setAttribute("aria-describedby", rule[1]);
      err.textContent = ok ? "" : res;
      return ok;
    }
    rules.forEach(function (rule) {
      document.getElementById(rule[0]).addEventListener("blur", function () { check(rule); });
    });
    form.addEventListener("submit", function (ev) {
      ev.preventDefault();
      var allOk = rules.map(check).every(Boolean);
      if (!allOk) {
        status.dataset.state = "error";
        status.textContent = "Confira os campos destacados antes de enviar.";
        var first = form.querySelector('[aria-invalid="true"]');
        if (first) { first.focus(); }
        return;
      }
      var fd = new FormData(form);
      var segs = fd.getAll("segmento").join(", ");
      var lines = [
        "Olá! Vim pelo site da MYB.",
        "*" + fd.get("tipo") + "*",
        "Nome: " + fd.get("nome"),
        "Empresa: " + fd.get("empresa") + (fd.get("cargo") ? " (" + fd.get("cargo") + ")" : ""),
        "WhatsApp: " + fd.get("telefone"),
        "E-mail: " + fd.get("email")
      ];
      if (segs) { lines.push("Sistemas: " + segs); }
      if (fd.get("cidade")) { lines.push("Cidade da obra: " + fd.get("cidade")); }
      if (fd.get("unidades")) { lines.push("Unidades: " + fd.get("unidades")); }
      if (fd.get("mensagem")) { lines.push("", String(fd.get("mensagem"))); }
      var url = "https://wa.me/" + WA + "?text=" + encodeURIComponent(lines.join("\n"));
      if (typeof window.fbq === "function") { window.fbq("track", "Lead"); }
      status.dataset.state = "ok";
      status.innerHTML = "";
      status.appendChild(document.createTextNode("Mensagem pronta. "));
      var a = document.createElement("a");
      a.href = url; a.target = "_blank"; a.rel = "noopener";
      a.textContent = "Abrir no WhatsApp e enviar";
      status.appendChild(a);
      status.appendChild(document.createTextNode(". Na conversa, anexe o PDF ou DWG."));
      try { window.open(url, "_blank", "noopener"); } catch (e) {}
    });
  }
})();
