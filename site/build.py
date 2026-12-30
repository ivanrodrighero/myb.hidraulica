#!/usr/bin/env python3
"""Gera o site estático da MYB Hidráulica (páginas HTML a partir de dados)."""
import html, json, os, urllib.parse
from linhas import LINHAS, PDF, YT
from pathlib import Path

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = ROOT

SITE = "https://www.myb.ind.br"
WA_NUM = "5511988200543"
WA_FMT = "(11) 98820-0543"
TEL = "(11) 3031-0808"
EMAIL = "vendas@myb.ind.br"
IG = "https://www.instagram.com/myb.hidraulica/"
LI = "https://www.linkedin.com/company/myb-solu%C3%A7%C3%B5es-para-sua-obra"
HOJE = "2026-12-27"


def wa(msg="Olá! Vim pelo site da MYB e quero falar com a engenharia."):
    return f"https://wa.me/{WA_NUM}?text=" + urllib.parse.quote(msg)


def e(s):
    return html.escape(s, quote=True)


# ---------------------------------------------------------------- icons
I = {
    "arrow": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
    "chev": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg>',
    "menu": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>',
    "check": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 6 9 17l-5-5"/></svg>',
    "upload": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 15V3M7 8l5-5 5 5M4 15v4a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-4"/></svg>',
    "download": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3v12M7 10l5 5 5-5M4 15v4a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-4"/></svg>',
    "wa": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12.04 2a9.9 9.9 0 0 0-8.5 14.98L2 22l5.17-1.5A9.93 9.93 0 1 0 12.04 2Zm0 18.15a8.2 8.2 0 0 1-4.2-1.15l-.3-.18-3.07.9.92-2.99-.2-.31a8.24 8.24 0 1 1 6.85 3.73Zm4.52-6.16c-.25-.13-1.47-.72-1.7-.8-.23-.09-.39-.13-.56.12-.16.25-.64.8-.79.97-.14.16-.29.19-.54.06a6.73 6.73 0 0 1-3.36-2.94c-.25-.44.25-.41.72-1.36.08-.16.04-.3-.02-.43-.06-.12-.56-1.34-.76-1.84-.2-.48-.4-.41-.56-.42h-.48a.92.92 0 0 0-.66.31 2.78 2.78 0 0 0-.87 2.07 4.84 4.84 0 0 0 1.01 2.57 11.06 11.06 0 0 0 4.23 3.74c1.58.68 2.2.74 2.99.62.48-.07 1.47-.6 1.68-1.18.21-.58.21-1.08.15-1.18-.06-.1-.23-.16-.48-.29Z"/></svg>',
    "ig": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor" stroke="none"/></svg>',
}

def versao(arq):
    """Muda quando o arquivo muda, para o navegador não usar a cópia antiga."""
    import hashlib
    return hashlib.sha256((Path(__file__).parent / "assets" / arq).read_bytes()).hexdigest()[:8]


LOGO = (
    '<svg viewBox="0 0 112 34" role="img" aria-label="MYB">'
    '<rect width="34" height="34" rx="8" fill="#2f6be0"/><rect x="39" width="34" height="34" rx="8" fill="#149ea8"/><rect x="78" width="34" height="34" rx="8" fill="#5e4fd6"/>'
    '<path fill="#fff" d="M9.27 24V10.7H12.37L17.87 19.75H16.24L21.6 10.7H24.7L24.73 24H21.27L21.23 15.97H21.83L17.82 22.69H16.15L12.02 15.97H12.74V24ZM54.11 24V18.37L54.97 20.63L49.03 10.7H53.01L57.29 17.91H54.99L59.31 10.7H62.97L57.04 20.63L57.88 18.37V24ZM89.03 24V10.7H95.82Q98.45 10.7 99.74 11.66Q101.03 12.63 101.03 14.17Q101.03 15.2 100.49 15.97Q99.96 16.75 98.98 17.19Q98 17.63 96.65 17.63L97.02 16.72Q98.42 16.72 99.47 17.15Q100.51 17.57 101.09 18.39Q101.68 19.2 101.68 20.35Q101.68 22.07 100.28 23.04Q98.89 24 96.2 24ZM92.74 21.29H95.91Q96.88 21.29 97.38 20.96Q97.88 20.62 97.88 19.94Q97.88 19.25 97.38 18.92Q96.88 18.58 95.91 18.58H92.48V15.99H95.33Q96.28 15.99 96.76 15.66Q97.23 15.33 97.23 14.7Q97.23 14.05 96.76 13.73Q96.28 13.41 95.33 13.41H92.74Z"/></svg>'
)

SEGMENTS = [
    ("agua-quente", "Água quente", "--quente", "Do aquecedor ao ponto de consumo, com dilatação, isolamento e fixação resolvidos no projeto.", "PPR PN20 e PN25, PERT tipo II, PPR com alma de alumínio"),
    ("agua-fria", "Água fria", "--fria", "Prumadas, barriletes, ramais e áreas molhadas com tubo, conexão e pressão de trabalho especificados.", "PPR PN12 e PN20, PE-Xa, PERT tipo II"),
    ("gas", "Gás", "--gas", "Redes de gás natural e GLP em termoplástico com alma de aço, do medidor ao fogão.", "Sigas Termofusão, Sigas Flex"),
    ("ar-condicionado", "Ar-condicionado", "--ar", "Infraestrutura frigorígena em multicamada para split, multi split e VRF, sem cobre.", "Sigas Air Tec"),
    ("industrializacao", "Industrialização predial", "--ind", "Kits, paredes hidráulicas e estruturas fabricados em série por tipologia, testados antes de sair.", "TH Kits, TH Steel e Steel Wall"),
    ("engenharia", "Engenharia e soluções construtivas", "--eng", "Levantamento, compatibilização e desenvolvimento de soluções para cada projeto.", "Levantamento de quantitativos, pranchas e comparativos"),
]
SEGMAP = {s[0]: s for s in SEGMENTS}
LINHAS_SLUGS = [l["slug"] for l in LINHAS] + ["linhas-tecnofluidos", "certificacoes-e-normas"]

NAV = [
    ("steel-wall.html", "Steel Wall"),
    ("tampa-de-shaft.html", "Tampas de shaft"),
    ("carenagem-plastica.html", "Carenagens"),
    ("kits-hidraulicos.html", "Kits hidráulicos"),
    ("produtos.html", "Produtos"),
    ("casos.html", "Casos"),
    ("sobre.html", "A MYB"),
]


def header(active):
    mega = "".join(
        f'<a href="{s[0]}.html"><i style="background:var({s[2]})"></i><div><strong>{e(s[1])}</strong><span>{e(s[4])}</span></div></a>'
        for s in SEGMENTS
    ) + '<a href="linhas-tecnofluidos.html"><i></i><div><strong>Linhas Tecnofluidos</strong><span>Ficha de cada produto: PPR, PERT, Sigas, Duratop e Demafix</span></div></a><a href="certificacoes-e-normas.html"><i></i><div><strong>Certificações e normas</strong><span>ABNT, Bureau Veritas, DVGW e aprovações</span></div></a>'
    seg_active = ' aria-current="page"' if active in SEGMAP or active in LINHAS_SLUGS else ""
    cur = ' aria-current="page"'
    links = "".join(
        f'<a href="{h}"{cur if active == h[:-5] else ""}>{t}</a>' for h, t in NAV
    )
    return f'''<a class="skip" href="#conteudo">Pular para o conteúdo</a>
<header class="site-header">
  <div class="wrap">
    <a class="brand" href="index.html" aria-label="MYB Hidráulica, página inicial">{LOGO}<span class="brand-text">MYB Hidráulica<small>Soluções para sua obra</small></span></a>
    <nav class="nav" id="nav" aria-label="Principal">
      <div class="nav-group">
        <button type="button" aria-expanded="false" aria-controls="mega"{seg_active}>Sistemas {I["chev"]}</button>
        <div class="mega" id="mega">{mega}</div>
      </div>
      {links}
      <a class="btn btn-signal nav-cta" href="contato.html">Enviar projeto</a>
    </nav>
    <a class="btn btn-navy header-cta" href="contato.html">Enviar projeto</a>
    <button class="menu-toggle" type="button" aria-label="Abrir menu" aria-expanded="false" aria-controls="nav">{I["menu"]}</button>
  </div>
</header>'''


def footer(cta=True):
    """cta=False (Contato): sem faixa de chamada e sem botão fixo, para não cobrir o formulário."""
    segs = "".join(f'<li><a href="{s[0]}.html">{e(s[1])}</a></li>' for s in SEGMENTS)
    band = f'''<section class="cta-band on-dark" aria-labelledby="cta-h">
  <div class="wrap">
    <div>
      <h2 id="cta-h">Mande o projeto da sua obra</h2>
      <p>PDF ou DWG, hidráulico ou de gás. A engenharia faz o levantamento, separa o que compensa virar kit e devolve a proposta.</p>
    </div>
    <div class="actions">
      <a class="btn btn-signal" href="contato.html">{I["upload"]} Enviar projeto</a>
      <a class="btn btn-line" href="{wa()}" target="_blank" rel="noopener">{I["wa"]} Falar no WhatsApp</a>
    </div>
  </div>
</section>''' if cta else ''
    return band + f'''<footer class="site-footer on-dark">
  <div class="wrap">
    <div class="foot-grid">
      <div>
        <a class="brand" href="index.html" aria-label="MYB Hidráulica">{LOGO}<span class="brand-text">MYB Hidráulica<small>Soluções para sua obra</small></span></a>
        <p style="margin-top:1rem">Engenharia, consultoria técnica e industrialização de instalações prediais com sistemas de tubulação em termoplásticos de alto desempenho.</p>
        <p><a href="{IG}" target="_blank" rel="noopener">Instagram</a> <a href="{LI}" target="_blank" rel="noopener">LinkedIn</a></p>
      </div>
      <div><h3>Sistemas</h3><ul>{segs}</ul></div>
      <div><h3>MYB</h3><ul>
        <li><a href="steel-wall.html">Steel Wall</a></li>
        <li><a href="tampa-de-shaft.html">Tampas de shaft</a></li>
        <li><a href="carenagem-plastica.html">Carenagens plásticas</a></li>
        <li><a href="kits-hidraulicos.html">Kits hidráulicos</a></li>
        <li><a href="parede-hidraulica.html">Parede hidráulica</a></li>
        <li><a href="produtos.html">Produtos</a></li>
        <li><a href="linhas-tecnofluidos.html">Linhas Tecnofluidos</a></li>
        <li><a href="certificacoes-e-normas.html">Certificações e normas</a></li>
        <li><a href="central-tecnica.html">Central técnica</a></li>
        <li><a href="casos.html">Casos</a></li>
        <li><a href="materiais.html">Catálogos e materiais</a></li>
        <li><a href="sobre.html">A MYB</a></li>
      </ul></div>
      <div><h3>Contato</h3><ul>
        <li><a href="{wa()}" target="_blank" rel="noopener">WhatsApp {WA_FMT}</a></li>
        <li><a href="tel:+551130310808">Telefone {TEL}</a></li>
        <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
        <li>Escritório: Av. Vital Brasil, 305, sala 805, Butantã, São Paulo, SP, 05503-001</li>
        <li>Fábrica: R. Alfredo Del Vigna, 198, Jordanésia, Cajamar, SP</li>
        <li>Seg. a qui. 8h às 18h, sex. 8h às 17h</li>
      </ul></div>
    </div>
    <div class="foot-bottom"><span>© 2026 MYB Soluções Hidráulicas. Todos os direitos reservados.</span><span>TH Kits, TH Flex, TH Steel</span></div>
  </div>
</footer>''' + (f'''<div class="acao-fixa"><a class="acao-projeto" href="contato.html">Enviar projeto</a><a class="acao-wa" href="{wa()}" target="_blank" rel="noopener" aria-label="Falar com a engenharia no WhatsApp">{I["wa"]}<span>WhatsApp</span></a></div>''' if cta else '')


TRILHA = {
    "tampa-de-shaft": [("Produtos", "produtos.html")], "carenagem-plastica": [("Produtos", "produtos.html")],
    "steel-wall": [("Produtos", "produtos.html")], "kits-hidraulicos": [("Produtos", "produtos.html")], "parede-hidraulica": [("Produtos", "produtos.html")],
}
TRILHA.update({l["slug"]: [("Linhas Tecnofluidos", "linhas-tecnofluidos.html")] for l in LINHAS})
TRILHA["linhas-tecnofluidos"] = [("Produtos", "produtos.html")]
TRILHA["certificacoes-e-normas"] = [("Linhas Tecnofluidos", "linhas-tecnofluidos.html")]


def breadcrumb(slug, nome):
    meio = [("Central técnica", "central-tecnica.html")] if slug.startswith("guia-") else TRILHA.get(slug, [])
    itens = [("Início", "")] + meio + [(nome, slug + ".html")]
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + "/" + h} for i, (n, h) in enumerate(itens)]}


def page(slug, title, desc, body, extra=None, foto="kits-ppr-2"):
    """extra: lista de blocos schema.org da página, além de empresa e trilha."""
    canonical = SITE + "/" + ("" if slug == "index" else slug + ".html")
    if len(desc) > 160:
        print("descrição longa:", slug, len(desc))
    graph = [EMPRESA, FABRICA] if slug in ("index", "contato", "sobre") else [EMPRESA]
    if slug == "index":
        graph.append({"@type": "WebSite", "@id": SITE + "/#site", "url": SITE + "/", "name": "MYB Hidráulica", "inLanguage": "pt-BR", "publisher": {"@id": SITE + "/#empresa"}})
    else:
        graph.append(breadcrumb(slug, title.split(" | ")[0].split(":")[0]))
    graph += extra or []
    ld = '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False) + "</script>"
    doc = f'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="claude:search" content="Prévia do site institucional e técnico da MYB Hidráulica, engenharia e fábrica de kits hidráulicos para construtoras. Tem páginas de kits, parede hidráulica, Steel Wall, sistemas de água, gás e ar-condicionado, guias técnicos, obras e contato. Azul-marinho e amarelo, com fotos reais da fábrica.">
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{SITE}/assets/img/compartilhar-myb.jpg">
<meta property="og:image:type" content="image/jpeg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="MYB Hidráulica: soluções de engenharia para todas as obras no Brasil">
<meta property="og:url" content="{canonical}">
<meta property="og:site_name" content="MYB Hidráulica">
<meta property="og:locale" content="pt_BR">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0b1118">
<link rel="icon" href="assets/img/favicon.svg" type="image/svg+xml">
<link rel="preload" href="assets/fonts/archivo-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/css/site.css?v={versao("css/site.css")}">
<script>document.documentElement.classList.add("js")</script>
{ld}
</head>
<body{" class=sem-acao" if slug == "contato" else ""}>
{header(slug)}
<main id="conteudo">
{body}
</main>
{footer(slug != "contato")}
<script src="assets/js/site.js?v={versao("js/site.js")}" defer></script>
{HOT if slug == "contato" else ""}{FIGURA if slug in ("index", "steel-wall") else ""}
</body>
</html>
'''
    with open(os.path.join(OUT, slug + ".html"), "w", encoding="utf-8") as f:
        f.write(doc)


def img(name, alt, sizes="(max-width: 900px) 100vw, 50vw", cls="", eager=False, ratio=None):
    st = f' style="aspect-ratio:{ratio}"' if ratio else ""
    lz = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    c = f' class="{cls}"' if cls else ""
    return f'<img{c} src="assets/img/{name}-1400.webp" srcset="assets/img/{name}-700.webp 700w, assets/img/{name}-1400.webp 1400w" sizes="{sizes}" alt="{e(alt)}" {lz}{st}>'


def page_hero(seg_c, crumbs, h1, lead, aside_title=None, aside_body=None, foto=None):
    cr = " / ".join(f'<a href="{h}">{e(t)}</a>' if h else e(t) for h, t in crumbs)
    aside = f'<aside><strong>{e(aside_title)}</strong>{aside_body}</aside>' if aside_title else "<div></div>"
    if foto:
        return f'''<section class="page-hero com-foto{" recorte" if "painel-" in foto else " produto" if "/tf/" in foto else ""}">
  <div class="wrap">
    <div>
      <nav class="crumbs" aria-label="Você está em">{cr}</nav>
      <h1>{h1}</h1>
      <p class="lead">{lead}</p>
      <div class="hero-actions"><a class="btn btn-navy" href="contato.html">{"Pedir comparativo" if crumbs[-1][1] == "Steel Wall" else "Pedir orçamento"}</a><a class="btn btn-line" href="{wa()}" target="_blank" rel="noopener">Falar no WhatsApp</a></div>
      {aside}
    </div>
    <figure>{foto}</figure>
  </div>
</section>'''
    mark = f'<span class="seg-mark" style="--c:var({seg_c})"></span>' if seg_c else ""
    style = f' style="--c:var({seg_c})"' if seg_c else ""
    return f'''<section class="page-hero"{style}>
  <div class="wrap">
    <div>
      <nav class="crumbs" aria-label="Você está em">{cr}</nav>
      {mark}
      <h1>{h1}</h1>
      <p class="lead">{lead}</p>
    </div>
    {aside}
  </div>
</section>'''


def sticky(title, text, cta_label="Enviar projeto", extra=""):
    return f'''<aside class="sticky-card{" tem-extra" if extra else ""}">
  <h3>{e(title)}</h3>
  <p>{text}</p>
  <a class="btn btn-navy" href="contato.html">{I["upload"]} {e(cta_label)}</a>
  <a class="btn btn-line" href="{wa()}" target="_blank" rel="noopener">{I["wa"]} WhatsApp</a>
  {extra}
</aside>'''


def faq(items):
    return '<div class="faq">' + "".join(f"<details><summary>{e(q)}</summary><div><p>{a}</p></div></details>" for q, a in items) + "</div>"


def spec(head, rows):
    th = "".join(f"<th scope=\"col\">{e(h)}</th>" for h in head)
    tr = "".join("<tr><th scope=\"row\">" + r[0] + "</th>" + "".join(f'<td data-l="{e(head[k + 1])}">{c}</td>' for k, c in enumerate(r[1:])) + "</tr>" for r in rows)
    return f'<div class="table-scroll"><table class="spec{" empilha" if len(head) > 2 else ""}"><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>'


HOT = '<script type="module">const h=self.claude?.hot,$=i=>document.getElementById(i),v=e=>/checkbox|radio/.test(e.type)?e.checked:e.value,was={},t={},L=new Promise(r=>addEventListener(\'DOMContentLoaded\',r)).then(()=>document.querySelectorAll(\'input,textarea,select\').forEach(e=>{if(/^[cr]|-o/.test(e.type)||!/[^a-z](file|select-m.*|pass(wd|words?|code|phrase|port)?|pwd|[a-z]*(secret|token)|(api|private)[\\W_]*keys?|cc(n.*)?|(credit|debit)?card(n.*)?|cv[vc]|security[\\W_]*(code|num.*)|ssn|iban|pin(code)?|t?otp|(account|routing)[\\W_]*n(um(ber)?|o)|one-time)[^a-z]/i.test([\'\',e.type,e.id,e.name,e.autocomplete,e.ariaLabel,e.placeholder,e.labels?.[0]?.textContent,\'\'].join().replace(/[A-Z]+/g,c=>\' \'+c)))was[e.id]=v(e)}));let n=0;for(const x of[\'keydown\',\'pointerdown\'])addEventListener(x,e=>e.isTrusted&&(n=0),true);addEventListener(\'input\',e=>{t[e.target.id]=1;h?.snapshot(()=>({_:Object.keys(t).filter(i=>i in was&&$(i)).map(i=>[i,was[i],v($(i))]),n:n+1}))},true);h?.ready(async d=>{await L;if((n=d.n|0)<9)d._?.forEach(([i,a,b])=>{const e=$(i),c=e&&v(e);if(e&&was[i]===a&&c!==b)if(b===!!b)e.click();else if(e.value=b,e.value!==b)e.value=c;else for(const x of[\'input\',\'change\'])e.dispatchEvent(new Event(x,{bubbles:true}))})})</script>'

FIGURA = f'<script src="assets/js/hairline-kernel.js?v={versao("js/hairline-kernel.js")}" defer></script><script src="assets/js/steel-wall-figura.js?v={versao("js/steel-wall-figura.js")}" defer></script>'

HORARIO = [
    {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday"], "opens": "08:00", "closes": "18:00"},
    {"@type": "OpeningHoursSpecification", "dayOfWeek": "Friday", "opens": "08:00", "closes": "17:00"},
]
EMPRESA = {
    "@type": "LocalBusiness", "@id": SITE + "/#empresa",
    "name": "MYB Soluções Hidráulicas", "alternateName": ["MYB Hidráulica", "MYB Soluções para sua Obra"],
    "description": "Engenharia e fábrica de kits hidráulicos e estruturas metálicas para instalações prediais de água, gás e ar-condicionado.",
    "url": SITE + "/", "email": EMAIL, "telephone": "+55-11-3031-0808", "image": SITE + "/assets/img/kits-ppr-2-1400.webp",
    "address": {"@type": "PostalAddress", "streetAddress": "Av. Vital Brasil, 305, sala 805, Butantã", "addressLocality": "São Paulo", "addressRegion": "SP", "postalCode": "05503-001", "addressCountry": "BR"},
    "openingHoursSpecification": HORARIO, "sameAs": [IG, LI],
    "contactPoint": {"@type": "ContactPoint", "telephone": "+55-11-98820-0543", "contactType": "sales", "availableLanguage": "pt-BR"},
    "knowsAbout": ["Kits hidráulicos industrializados", "Parede hidráulica", "Shaft modular", "PPR", "PERT", "PEX", "Sigas Termofusão", "Instalações prediais de água, gás e ar-condicionado"],
}
FABRICA = {
    "@type": "LocalBusiness", "@id": SITE + "/#fabrica", "name": "MYB Soluções Hidráulicas, fábrica de Cajamar",
    "parentOrganization": {"@id": SITE + "/#empresa"}, "url": SITE + "/sobre.html", "telephone": "+55-11-3031-0808", "image": SITE + "/assets/img/fabrica-linha-1400.webp",
    "address": {"@type": "PostalAddress", "streetAddress": "R. Alfredo Del Vigna, 198, Jordanésia", "addressLocality": "Cajamar", "addressRegion": "SP", "addressCountry": "BR"},
}


def servico(nome, desc, slug):
    return {"@type": "Service", "name": nome, "description": desc, "url": f"{SITE}/{slug}.html", "provider": {"@id": SITE + "/#empresa"}, "areaServed": {"@type": "Country", "name": "Brasil"}, "audience": {"@type": "BusinessAudience", "audienceType": "Construtoras, projetistas e instaladoras"}}


# (arquivo assets/img/logo-*.webp, nome).
BUILDERS = [("cyrela", "Cyrela"), ("vibra", "Vibra Residencial"), ("trisul", "Trisul"), ("helbor", "Helbor"), ("sinco", "Sinco"),
            ("rocontec", "Rocontec"), ("bild", "Bild Desenvolvimento Imobiliário"),
            ("mundo-apto", "Mundo Apto"), ("moura-dubeux", "Moura Dubeux"), ("vitacon", "Vitacon"), ("unita", "Unità Engenharia"), ("aldana-engenharia", "Aldana Engenharia")]


def logo_li(arq, nome):
    """Todos os logos com a mesma área visual: quanto mais largo, mais baixo."""
    from PIL import Image
    w, h = Image.open(os.path.join(ROOT, "assets/img", f"logo-{arq}.webp")).size
    lw = round((5200 * w / h) ** 0.5)
    return f'<li><img src="assets/img/logo-{arq}.webp" width="{lw}" height="{round(lw * h / w)}" alt="{e(nome)}" loading="lazy" decoding="async"></li>'
# (arquivo da foto, nome no site, construtora, o que a perspectiva mostra)
OBRAS = [
    ("casa-eden-by-yoo", "Casa Eden by YOO", "Cyrela", "fachada"),
    ("infinity-brooklin", "Infinity Brooklin", "Sinco", "duas torres"),
    ("the-collection-vila-clementino", "The Collection Vila Clementino", "Trisul", "fachada"),
    ("helbor-clube-patteo", "Helbor Clube Patteo São Bernardo", "Helbor", "fachada"),
    ("brooklin-senses", "Brooklin Senses", "Cyrela", "fachada"),
    ("casa-senses", "Casa Senses", "Cyrela", "fachada"),
    ("casa-ibirapuera-residences", "Casa Ibirapuera Residences", "Cyrela", "varandas"),
    ("casa-ibirapuera-apartments", "Casa Ibirapuera Apartments", "Cyrela", "fachada"),
    ("chanes-street", "Chanés Street", "Sinco", "fachada"),
    ("vibra-parque-cidade-universitaria", "Vibra Parque Cidade Universitária", "Vibra", "fachada"),
    ("quartier-capote", "Quartier Capote by You", "Rocontec", "fachada"),
    ("vivaz-connection-klabin", "Vivaz Connection Klabin", "Cyrela", "fachada"),
    ("mundo-apto-alto-do-ipiranga", "Mundo Apto Alto do Ipiranga", "Mundo Apto", "fachada"),
    ("seven-living", "Seven Living", "Máximo Aldana", "fachada"),
]

def comparativo():
    """Barras empilhadas do estudo de 450 unidades. Larguras relativas ao maior total."""
    maior = 545291
    linhas = [
        ("Alvenaria + drywall", "R$ 545.291", [("Kits", 182364, "k"), ("Alvenaria", 269994, "a"), ("Drywall", 92933, "d")]),
        ("Steel Wall", "R$ 452.822", [("Kits", 225789, "k"), ("Drywall", 227033, "d")]),
    ]
    out = ""
    for nome, total, partes in linhas:
        segs = "".join(f'<span class="{c}" style="width:{v / maior * 100:.2f}%"><b>{n}</b> <em>R$ {f"{v:,}".replace(",", ".")}</em></span>' for n, v, c in partes)
        leg = "".join(f'<li class="{c}">{n} <em>R$ {f"{v:,}".replace(",", ".")}</em></li>' for n, v, c in partes)
        out += f'<div class="barra"><p><strong>{nome}</strong><span class="num">{total}</span></p><div class="pilha">{segs}</div><ul class="legenda">{leg}</ul></div>'
    return f'<div class="barras" role="group" aria-label="Comparativo de custo do shaft em obra de 450 unidades">{out}</div>'


def figura_steel():
    return '''<figure class="figura" data-steel-wall>
  <div data-hairline data-hairline-theme="light" role="img" aria-label="Desenho do Steel Wall: o módulo menor apoiado no piso e o maior encaixado em cima, até o teto. Os botões abaixo separam e montam os módulos."></div>
  <figcaption><span data-read aria-live="polite">Montado, do piso ao teto</span>
    <span class="opcoes"><button type="button" data-aberto="0" aria-pressed="true">Montado</button><button type="button" data-aberto="1" aria-pressed="false">Separado</button></span></figcaption>
</figure>'''


# ================================================================ PAREDE INTERATIVA
# (id, botão, título, texto, [(rótulo, valor)]). Posições e códigos: página 2 e páginas 4 a 6 do catálogo MYB.
PAREDE_KITS = [
    ("chuveiro", "Chuveiro", "Kit de chuveiro", "Registros, tubos e ponto do chuveiro já fixados no quadro. Serve para drywall e para alvenaria convencional.",
     [("Material", "PPR ou PERT"), ("Registros", "Gaveta de 3/4 e pressão de 1/2 ou 3/4"), ("Opções", "Versão para chuveiro elétrico e modelos personalizados")]),
    ("lavatorio", "Lavatório", "Kit lavatório", "Travessa com os pontos de água quente e água fria na distância definida em projeto.",
     [("Material", "PPR ou PERT"), ("Códigos", "TR003 e TR007")]),
    ("chassi", "Chassi", "Kit chassi", "Quadro galvanizado com os registros de água fria e quente, fixado na parede abaixo da cuba. A carenagem cobre o conjunto.",
     [("Ambientes", "Cozinha com cuba simples ou dupla, lavatório, lavabo e varanda"), ("Opções", "Ponto para geladeira ou máquina de lavar louça")]),
    ("vaso", "Vaso sanitário", "Kit vaso sanitário", "Travessa com o ponto de água do vaso na altura definida em projeto.",
     [("Material", "PPR ou PERT"), ("Códigos", "TR001 e TR005")]),
    ("ducha", "Ducha higiênica", "Kit ducha higiênica", "Travessa com o ponto da ducha higiênica, ao lado do vaso.",
     [("Material", "PPR ou PERT"), ("Códigos", "TR002 e TR006")]),
    ("chicote", "Chicote", "Kit chicote", "Sub-ramais flexíveis que levam a água até cada ponto do ambiente.",
     [("Material", "PERT"), ("Ambientes", "Banho, cozinha, lavabo e varanda gourmet"), ("Opções", "Só água fria, ou fria e quente")]),
    ("esgoto", "Esgoto", "Sistema de esgoto", "Tubos e conexões para a rede de esgoto do prédio. A MYB fornece o sistema completo.",
     [("Linhas", "Duratop X e XR"), ("União", "Junta deslizante com anel de vedação, sem adesivo")]),
    ("travessa", "Travessas", "Travessas TH Steel", "Suportes que fixam os kits hidráulicos entre os montantes da parede de drywall.",
     [("Opções", "Travessa para registro geral e peças sob encomenda")]),
]
PAREDE_SVG = """<svg viewBox="130 345 970 1300" role="img" aria-labelledby="parede-t">
          <title id="parede-t">Esquema de uma parede de drywall com os kits hidráulicos e o esgoto nas suas posições</title>
          <g class="studs">
            <path d="M180 383h870v1177H180z M385 383v1177 M590 383v1177 M800 383v1177"/>
          </g>
          <g class="kit" data-kit="travessa">
            <path class="plate" d="M187 1012h191v28H187z M597 781h196v28H597z M392 1406h191v28H392z"/>
          </g>
          <g class="kit" data-kit="chicote">
            <path class="flex cold" d="M247 1217c-6 60-34 110-34 170s8 100 8 158c4 60 60 66 160 58s300 4 390-6c50-6 66-14 66-52"/>
            <path class="flex hot" d="M317 1217c8 60-6 200 0 328 4 46 40 40 130 34s220 4 320-2 130 14 190 4c30-6 38-10 38-36"/>
            <path class="flex cold" d="M637 1383c4 66 11 100 11 199 M745 1476v112"/>
            <path class="sleeve" d="M221 1536v36 M317 1536v36 M648 1536v36 M745 1536v36 M837 1536v36 M995 1536v36"/>
          </g>
          <g class="kit" data-kit="esgoto">
            <path class="drain" d="M286 1560v34q0 28 28 28h606q28 0 28-28v-34"/>
          </g>
          <g class="kit" data-kit="chassi">
            <path class="frame" d="M210 1262h152v282H210z"/>
            <path class="plate" d="M210 1302h152v36H210z M210 1470h152v22H210z"/>
            <path class="pipe cold" d="M247 1320v161"/>
            <path class="pipe hot" d="M325 1320v161"/>
            <g class="brass"><circle cx="247" cy="1320" r="14"/><circle cx="325" cy="1320" r="14"/></g>
          </g>
          <g class="kit" data-kit="lavatorio">
            <path class="plate" d="M187 1190h191v28H187z"/>
            <g class="brass"><circle cx="247" cy="1204" r="13"/><circle cx="317" cy="1204" r="13"/></g>
          </g>
          <g class="kit" data-kit="vaso">
            <path class="plate" d="M597 1276h196v28H597z M597 1356h196v28H597z"/>
            <g class="brass"><circle cx="637" cy="1370" r="13"/></g>
          </g>
          <g class="kit" data-kit="ducha">
            <path class="plate" d="M597 1449h196v28H597z"/>
            <g class="brass"><circle cx="745" cy="1463" r="13"/></g>
          </g>
          <g class="kit on" data-kit="chuveiro">
            <path class="flex cold" d="M837 1545c4-120 16-240 12-340s-10-120-10-190"/>
            <path class="flex hot" d="M995 1545c-10-120 6-240 6-340s-4-120-4-190"/>
            <path class="frame" d="M812 550h226v464H812z"/>
            <path class="plate" d="M808 550h234v37H808z M808 676h234v36H808z M808 978h234v36H808z"/>
            <path class="pipe cold" d="M839 994V696"/>
            <path class="pipe hot" d="M997 994V696"/>
            <path class="pipe mix" d="M918 970V570"/>
            <path class="joint" d="M839 994h52l27-24 27 24h52"/>
            <g class="brass"><circle cx="918" cy="568" r="14"/><circle cx="839" cy="694" r="15"/><circle cx="997" cy="694" r="15"/><circle cx="868" cy="994" r="15"/><circle cx="968" cy="994" r="15"/></g>
          </g>
        </svg>"""


def parede_interativa():
    bts = "".join(f'<button type="button" data-kit="{k[0]}" aria-pressed="{"true" if i == 0 else "false"}">{e(k[1])}</button>' for i, k in enumerate(PAREDE_KITS))
    info = ""
    for i, (id_, _, tit, txt, dl) in enumerate(PAREDE_KITS):
        d = "".join(f"<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>" for a, b in dl)
        info += f'<article data-info="{id_}"{" hidden" if i else ""}><h3>{e(tit)}</h3><p>{e(txt)}</p>{f"<dl>{d}</dl>" if d else ""}</article>'
    return f'''<section class="parede on-dark" id="parede" aria-labelledby="parede-h">
  <div class="wrap parede-grid">
    <h2 id="parede-h">Escolha um item e veja onde ele entra na parede</h2>
    <div class="picker" role="group" aria-label="Itens da parede">{bts}</div>
    <figure>{PAREDE_SVG}
      <figcaption><span class="k-cold">Água fria</span><span class="k-hot">Água quente</span><span>Esquema ilustrativo</span></figcaption></figure>
    <div class="info" aria-live="polite">{info}<p><a class="mais" href="kits-hidraulicos.html">Ver todos os kits e códigos</a></p></div>
  </div>
</section>'''


# ================================================================ HOME
def build_home():
    seg_rows = "".join(
        f'<li style="--c:var({s[2]})"><a href="{s[0]}.html"><h3>{e(s[1])}</h3><p>{e(s[3])}</p><span class="sys">{e(s[4])}</span></a></li>' for s in SEGMENTS)
    reels = [
        ("reel-1", "Teste de estanqueidade: nenhum kit sai sem ele"), ("reel-2", "Sigas: a obra sem cobre na rede de gás"),
        ("reel-3", "Steel Wall: o shaft que chega em 2 partes"), ("reel-4", "PPR termofusão: duas peças viram uma"),
        ("reel-5", "Kit de chuveiro com aquecedor"), ("reel-6", "Conexão por anel deslizante"),
    ]
    reel_html = "".join(f'<a href="{IG}" target="_blank" rel="noopener"><img src="assets/img/{r}.webp" alt="Reel: {e(t)}" loading="lazy" width="432" height="768"></a>' for r, t in reels)
    prods = [
        ("kits-hidraulicos.html", "kit-chuveiro-estudio", "Kit de chuveiro", "Registro ou misturador já montado no quadro metálico, em PPR ou PERT."),
        ("parede-hidraulica.html", "parede-hidraulica-estudio", "Parede hidráulica", "Pontos do aquecedor, do tanque e do esgoto numa estrutura só, do piso ao teto."),
        ("kits-hidraulicos.html#lavatorio", "chassi-lavatorio-estudio", "Kit chassi para lavatório", "Registros de água fria e quente fixados abaixo do lavatório, com carenagem por cima."),
    ]
    prod_html = "".join(f'<li><a href="{h}">{img(i, n, "(max-width: 700px) 34vw, 180px")}<div><h3>{e(n)}</h3><p>{e(t)}</p></div></a></li>' for h, i, n, t in prods)
    body = f'''
<section class="abre on-dark">
  <div class="abre-texto">
    <h1>O futuro da instalação predial sai pronto da fábrica</h1>
    <p class="lead">A MYB lê o projeto da construtora e entrega o shaft, os kits e o acabamento prontos para instalar, com o restante do material de água, gás e esgoto.</p>
    <p class="abre-chamada">Se você tem 1 ou 1.000 apartamentos, nós temos a solução.</p>
    <div class="hero-actions">
      <a class="btn btn-signal" href="contato.html">Enviar projeto</a>
      <a class="btn btn-line" href="{wa()}" target="_blank" rel="noopener">Falar no WhatsApp</a>
    </div>
  </div>
  <ul class="paineis">
    <li><a href="steel-wall.html"><span class="painel"><img src="assets/img/painel-steel.webp" width="446" height="1700" alt="Steel Wall: shaft em estrutura galvanizada com tubos e registros, do piso ao teto" fetchpriority="high"></span><span class="base">Steel Wall</span></a></li>
    <li><a href="tampa-de-shaft.html"><span class="painel"><img src="assets/img/painel-tampa.webp" width="893" height="900" alt="Tampas de shaft em PVC branco, fechada e ventilada"></span><span class="base">Tampas de shaft</span></a></li>
    <li><a href="carenagem-plastica.html"><span class="painel"><img src="assets/img/painel-carenagem.webp" width="515" height="1100" alt="Carenagem plástica branca para lavatório, com rasgo para o esgoto"></span><span class="base">Carenagens plásticas</span></a></li>
  </ul>
</section>

<section class="faixa-clientes" aria-labelledby="cl-h">
  <div class="wrap">
    <h2 id="cl-h">Construtoras atendidas pela MYB</h2>
    <ul class="clients">{"".join(logo_li(*b) for b in BUILDERS)}</ul>
    <a class="mais" href="casos.html">Ver obras e casos</a>
  </div>
</section>

<section class="section bg-aco" aria-labelledby="sw-h">
  <div class="wrap">
    <div class="steel">
      <div>
        <h2 id="sw-h">Steel Wall: o shaft que troca a alvenaria por estrutura metálica</h2>
        <p class="lead">São dois módulos de aço galvanizado. O menor fica no piso, o maior encaixa em cima e vai até o teto. A estrutura sustenta os kits e recebe a placa de drywall direto.</p>
        <p><a class="btn btn-navy" href="steel-wall.html">Conhecer o Steel Wall</a></p>
      </div>
      {figura_steel()}
    </div>
    <div class="conta">
      <h3>Num estudo com 450 unidades, o custo do shaft caiu R$ 92.469</h3>
      {comparativo()}
      <p class="small">O kit com estrutura custa mais. A diferença vem da alvenaria que deixa de existir. O resultado varia conforme o projeto.</p>
    </div>
  </div>
</section>

<section class="section" aria-labelledby="ac-h">
  <div class="wrap">
    <h2 id="ac-h">O acabamento também sai do projeto</h2>
    <ul class="duo">
      <li><a href="tampa-de-shaft.html"><span class="painel"><img src="assets/img/painel-tampa.webp" width="893" height="900" alt="Tampa de shaft fechada e tampa ventilada, em PVC branco" loading="lazy" decoding="async"></span><h3>Tampas de shaft</h3><p>Fechadas ou ventiladas, em PVC. Dão acesso ao registro sem quebrar a parede. De 300 × 200 e 500 × 300 mm, ou sob encomenda.</p></a></li>
      <li><a href="carenagem-plastica.html"><span class="painel"><img src="assets/img/painel-carenagem.webp" width="515" height="1100" alt="Carenagem plástica para lavatório, com rasgo para o esgoto" loading="lazy" decoding="async"></span><h3>Carenagens plásticas</h3><p>Em PVC, para lavatório, lavabo, cozinha e área gourmet. Cobrem registros, água e esgoto, com o rasgo na altura do projeto.</p></a></li>
    </ul>
    <p class="small" style="margin:1.5rem 0 0">Imagens ilustrativas em 3D.</p>
  </div>
</section>

{parede_interativa()}

<section class="section" aria-labelledby="proc-h">
  <div class="wrap processo">
    <figure class="prancha"><img src="assets/img/prancha-kit.webp" alt="Prancha de aprovação de um kit de chuveiro, com cotas da estrutura e posição do registro" loading="lazy" width="822" height="869"><figcaption>Prancha enviada para aprovação antes da produção.</figcaption></figure>
    <div>
      <h2 id="proc-h">Do projeto à entrega</h2>
      <ol class="etapas">
        <li><h3>Você envia o projeto</h3><p>Hidráulico ou de gás, em PDF ou DWG, com o número de unidades por tipologia.</p></li>
        <li><h3>A engenharia faz o levantamento</h3><p>Quantitativos, compatibilização dos pontos e a lista do que compensa virar kit.</p></li>
        <li><h3>Você aprova a prancha</h3><p>Uma por tipologia. Depois da aprovação, os kits entram em produção e passam por teste de estanqueidade.</p></li>
        <li><h3>A obra recebe identificado</h3><p>Kits separados por pavimento e unidade, junto com o material solto.</p></li>
      </ol>
    </div>
  </div>
</section>

<section class="section on-dark pronto" aria-labelledby="fab-h">
  <div class="wrap fabrica-grid">
    <figure><img src="assets/img/cena-1400.webp" srcset="assets/img/cena-700.webp 800w, assets/img/cena-1400.webp 1500w" sizes="(max-width: 900px) 100vw, 50vw" width="1500" height="1398" alt="Kit de chuveiro em PPR e paredes hidráulicas MYB em série, prontos para instalar" loading="lazy" decoding="async"></figure>
    <div>
      <h2 id="fab-h">O que sai pronto da fábrica</h2>
      <p class="lead">Cada tipologia do prédio vira um kit na cota do projeto. No andar, o instalador fixa e liga.</p>
      <ul class="prontos">{prod_html}</ul>
      <p><a class="mais" href="kits-hidraulicos.html">Ver todos os kits hidráulicos</a></p>
    </div>
  </div>
</section>

<section class="galpao" aria-labelledby="gal-h">
  <figure><img src="assets/img/fabrica-ilustrativa-1400.webp" srcset="assets/img/fabrica-ilustrativa-700.webp 700w, assets/img/fabrica-ilustrativa-1400.webp 1672w" sizes="100vw" width="1672" height="941" alt="Imagem ilustrativa de uma fábrica com a marca MYB, com kits de PPR empilhados e bancadas de montagem" loading="lazy" decoding="async"></figure>
  <div class="wrap"><div class="galpao-nota"><h2 id="gal-h">Até 20 mil kits por mês</h2><p>É a capacidade de produção da MYB. A fábrica fica em Cajamar (SP) e também produz as estruturas metálicas. <small>Imagem ilustrativa.</small></p><a href="sobre.html">Conhecer a MYB</a></div></div>
</section>

<section class="section" aria-labelledby="rep-h">
  <div class="wrap">
    <h2 id="rep-h">Fabricante de chapas metálicas e representante Tecnofluidos</h2>
    <div class="papeis">
      <div>
        <h3>O que a MYB fabrica</h3>
        <p>Estruturas e peças feitas a partir do projeto da obra.</p>
        <ul><li><a href="steel-wall.html">Steel Wall</a></li><li><a href="tampa-de-shaft.html">Tampas de shaft</a></li><li><a href="carenagem-plastica.html">Carenagens</a></li><li><a href="kits-hidraulicos.html">Kits hidráulicos</a></li><li><a href="parede-hidraulica.html">Parede hidráulica</a></li></ul>
      </div>
      <div>
        <h3>O que a MYB representa</h3>
        <p>Os sistemas de tubulação da Tecnofluidos, com manual, certificação e garantia do fabricante.</p>
        <ul>{"".join(f'<li><a href="{l["slug"]}.html">{e(l["nome"])}</a></li>' for l in LINHAS)}<li><a href="linhas-tecnofluidos.html">Ver todas as linhas</a></li></ul>
      </div>
    </div>
    <ul class="papeis-fotos">{"".join(f'<li><a href="{l["slug"]}.html">{tf(l["foto"], l["alt"])}<span>{e(l["nome"])}</span></a></li>' for l in LINHAS if l["slug"] in ("acqua-system-ppr", "acqua-system-flex-pert", "sigas-flex", "sigas-air-tec", "duratop"))}</ul>
  </div>
</section>

<section class="section bg-aco" aria-labelledby="seg-h">
  <div class="wrap">
    <h2 id="seg-h">Sistemas que a MYB especifica e fornece</h2>
    <ul class="sistemas" id="sistemas">{seg_rows}</ul>
  </div>
</section>

<section class="section bg-aco" aria-labelledby="ct-h">
  <div class="wrap central">
    <div><h2 id="ct-h">Central técnica</h2><p>Guias para decidir sistema, norma e método antes de comprar.</p><p><a class="mais" href="central-tecnica.html">Ver todos os guias</a></p></div>
    <ul class="guides">{guide_links()}</ul>
  </div>
</section>

<section class="section" aria-labelledby="ig-h">
  <div class="wrap">
    <h2 id="ig-h">Vídeos da fábrica e da obra</h2>
    <p><a class="mais" href="{IG}" target="_blank" rel="noopener">Seguir @myb.hidraulica no Instagram</a></p>
    <div class="reels">{reel_html}</div>
  </div>
</section>
'''
    page("index", "Soluções de engenharia para todas as obras no Brasil! | MYB",
         "Kits hidráulicos, Steel Wall e material de água, gás e esgoto para obras em todo o Brasil. Engenharia que lê o projeto e fábrica em Cajamar (SP).", body)


GUIDES = [
    ("guia-ppr-pex-pert", "PPR, PEX ou PERT: qual tubo usar em cada trecho", "--quente", "Água quente e fria", "Rígido por termofusão ou flexível por união mecânica: o que muda na prumada, no kit e no ramal."),
    ("guia-termofusao-ppr", "Termofusão de PPR: como funciona e onde estão os cuidados", "--fria", "Água quente e fria", "O que acontece a 260 °C, por que a junta não leva cola e o que conferir na obra."),
    ("guia-gas-sem-cobre", "Tubulação de gás sem cobre: Sigas na prumada e no ramal", "--gas", "Gás", "Composição do tubo, normas ABNT e a diferença entre Termofusão e Flex."),
    ("guia-ar-condicionado-multicamada", "Ar-condicionado em tubo multicamada no lugar do cobre", "--ar", "Ar-condicionado", "Fluidos, pressão e temperatura que o tubo atende, e o que confirmar com o fabricante."),
    ("guia-kit-hidraulico", "Kit hidráulico ou montagem no andar: o que muda na obra", "--ind", "Industrialização", "O que passa para a fábrica, o que fica com o instalador e como comparar o custo."),
    ("guia-shaft-visitavel", "Shaft visitável: como prever manutenção sem quebra", "--eng", "Engenharia", "Tampas, painéis e módulos removíveis, e o que decidir ainda no projeto."),
]


def guide_links(limit=None, h="h3"):
    return "".join(f'<li><a href="{g[0]}.html"><{h}>{e(g[1])}</{h}><p>{e(g[4])}</p></a></li>' for g in GUIDES[:limit])


# ================================================================ SEGMENTS
GAS_PASSOS = [
    (1, 760, 1293, 'Prumada.', 'O tubo rígido de Sigas Termofusão sobe pelo prédio com as derivações do pavimento.', 'Painel Sigas Flex com a prumada amarela inteira, duas derivações e os tubos flexíveis ao lado'),
    (2, 760, 1406, 'Derivação.', 'Cada saída roscada espera um medidor. Ao lado, o Flex já está fixado na parede.', 'Prumada vista de lado, com as saídas roscadas das derivações e os terminais de latão do Sigas Flex'),
    (3, 760, 1351, 'Medidor.', 'O gás entra e sai do medidor em Sigas Flex.', 'Dois medidores de gás ligados à prumada e ao ramal por tubo Sigas Flex'),
    (4, 581, 1032, 'Chegada na unidade.', 'O tubo rígido passa para o Flex, com registro de corte.', 'Transição do Sigas Termofusão para o Sigas Flex com registro, em parede azulejada'),
]

SEG_CONTENT = {
"agua-quente": dict(
    title="Água quente",
    lead="Sistemas para água quente em edifícios residenciais e comerciais, do aquecedor ao ponto de consumo, com tubo, conexão, isolamento e fixação especificados para a temperatura e a pressão de trabalho.",
    aside=("Sistemas que especificamos", "<p>PPR Acqua System PN20 e PN25, PERT tipo II Acqua System Flex, PPR com alma de alumínio (Acqua Lúminum)</p>"),
    photo=("kit-chuveiro-ppr", "Kit de chuveiro em PPR com misturador, montado na estrutura metálica", "kit-chuveiro-pert", "Kit de chuveiro em PERT, com tubo flexível e registros, montado na estrutura metálica"),
    body=lambda: f'''
<h2>Qual sistema em cada trecho</h2>
<p>Na água quente, o que decide o sistema é a combinação de temperatura, pressão, traçado e forma de instalação. Em prédios, o mais comum é PPR nas prumadas e nos kits rígidos, e PERT nos ramais que correm por dentro do drywall.</p>
{spec(["Sistema", "União", "Diâmetros", "Onde rende mais"], [
    ["<a href=\"acqua-system-ppr.html\">PPR PN20 e PN25</a>", "Termofusão a 260 °C, sem rosca, solda ou cola", "PN20 até 125 mm, PN25 até 110 mm", "Prumadas, barriletes, kits rígidos de chuveiro e aquecedor"],
    ["<a href=\"acqua-system-flex-pert.html\">PERT tipo II</a>", "Mecânica: anel deslizante ou crimpagem", "16 a 32 mm", "Ramais ponto a ponto em drywall, ligação ao misturador"],
    ["PPR com alma de alumínio", "Termofusão, após raspar a camada externa", "Linha Acqua Lúminum", "Trechos aparentes, onde a dilatação precisa ser menor"],
])}
<h2>O que resolver no projeto</h2>
<ul>
  <li><strong>Dilatação térmica.</strong> O tubo de água quente se movimenta com a temperatura. Pontos fixos e deslizantes precisam estar definidos no projeto e na fixação.</li>
  <li><strong>Isolamento.</strong> Tubulação isolada perde menos calor no caminho e evita condensação. A MYB entrega o trecho já isolado de fábrica quando o projeto pede.</li>
  <li><strong>Raios UV.</strong> PPR e PERT não devem ficar expostos ao sol sem proteção.</li>
  <li><strong>Transição para metal.</strong> Registros, misturadores e aquecedores se ligam por peças de transição rosca-fusão, nunca por rosca aberta no tubo.</li>
  <li><strong>Ponto e fixação do aquecedor.</strong> Na parede hidráulica, as chapas de fixação do aquecedor e do tanque saem da fábrica posicionadas e identificadas.</li>
</ul>
<h2>Como a MYB entra</h2>
<p>Kits de chuveiro com registro ou misturador, em PPR ou PERT, para chuveiro elétrico ou com aquecedor; paredes hidráulicas com ponto do aquecedor; e o restante do material da obra no mesmo pedido. Os tubos e conexões são das linhas Acqua System, da Tecnofluidos, com garantia do fabricante.</p>
<h2>Dúvidas frequentes</h2>
{faq([
    ("PPR ou PERT na água quente?", "Os dois servem. O PPR é rígido e forma uma peça só na termofusão, o que favorece prumadas e kits. O PERT é flexível, usa menos conexões e corre melhor dentro do drywall. Muitas obras usam os dois, cada um no seu trecho."),
    ("Preciso isolar a tubulação de água quente?", "Em trechos longos ou que passam por áreas frias, sim: o isolamento reduz a perda de calor e a espera pela água quente no ponto. O projeto define onde."),
    ("Posso ligar o PPR direto num registro metálico?", "Não por rosca no tubo. A ligação é feita com conexão de transição, que tem inserto metálico de um lado e termofusão do outro."),
    ("Dá para usar PERT com aquecedor a gás?", "Sim, dentro dos limites de pressão e temperatura do fabricante: 10 bar na água fria e 6 bar a 70 °C para o PERT tipo II."),
])}'''),

"agua-fria": dict(
    title="Água fria",
    lead="Prumadas, barriletes, ramais e áreas molhadas com tubo, conexão e pressão de trabalho especificados, dimensionados conforme a ABNT NBR 5626.",
    aside=("Sistemas que especificamos", "<p>PPR Acqua System PN12 e PN20, PE-Xa (ABNT NBR 15939), PERT tipo II (ISO 22391)</p>"),
    photo=("kits-registros-larga", "Kits de água fria com registros montados no galpão da MYB"),
    body=lambda: f'''
<h2>Qual sistema em cada trecho</h2>
<p>A água fria concentra muito material na obra. O sistema certo em cada trecho reduz conexões e tempo de instalação.</p>
{spec(["Sistema", "Pressão / classe", "Diâmetros", "Onde rende mais"], [
    ["<a href=\"acqua-system-ppr.html\">PPR PN12</a>", "Somente água fria (linhas azuis no tubo)", "20 a 160 mm", "Prumadas e barriletes de água fria"],
    ["PPR PN20", "Água fria e quente", "20 a 125 mm", "Kits, cavaletes e trechos que dividem o shaft com a água quente"],
    ["PE-Xa", "ABNT NBR 15939", "16 a 32 mm", "Ramais flexíveis, distribuição por manifold"],
    ["<a href=\"acqua-system-flex-pert.html\">PERT (PE-RT tipo II)</a>", "10 bar na água fria, ISO 22391", "16 a 32 mm", "Ramais ponto a ponto, área de serviço, cozinha"],
])}
<div class="note"><strong>Ligação entre sistemas.</strong> PERT e PE-Xa se ligam ao PPR por adaptador de transição, não por termofusão direta.</div>
<h2>O que resolver no projeto</h2>
<ul>
  <li><strong>Pontos por tipologia.</strong> Lavatório, vaso, ducha higiênica, pia, máquina de lavar e tanque: cada ponto com altura e afastamento definidos vira cota de fábrica.</li>
  <li><strong>Registros e medição.</strong> Registro geral, de gaveta e de pressão, e cavaletes de medição individualizada no shaft.</li>
  <li><strong>Fixação.</strong> Prumadas fixadas com suportes de engenharia (<a href="demafix.html">Demafix</a>), com pontos fixos e deslizantes.</li>
  <li><strong>Raio de curvatura.</strong> Nos tubos flexíveis, respeitar o raio mínimo: 5 vezes o diâmetro no PERT e 6 vezes no PE-Xa.</li>
</ul>
<h2>Como a MYB entra</h2>
<p>Kits de área de serviço, travessas de registro, kits chicote para os sub-ramais e cavaletes modulares de shaft, todos montados por tipologia e testados antes da entrega. O restante do material de água fria vai no mesmo pedido.</p>
<h2>Dúvidas frequentes</h2>
{faq([
    ("PPR PN12 serve para água quente?", "Não. O PN12 é para água fria. Onde houver água quente, a especificação é PN20 ou PN25."),
    ("Por que usar tubo flexível nos ramais?", "Porque ele vai do registro ao ponto sem conexões no meio do caminho. Menos conexões significam menos mão de obra e menos pontos com risco de vazamento."),
    ("Qual norma vale para a instalação predial de água?", "A ABNT NBR 5626, que trata de sistemas prediais de água fria e água quente. Os tubos seguem normas de produto próprias, como a NBR 15939 para o PE-Xa."),
])}'''),

"gas": dict(
    title="Gás",
    lead="Redes de gás natural e GLP em termoplástico com alma de aço, da prumada ao ponto do fogão, sem solda, sem selante e sem valor de sucata no canteiro.",
    aside=("Sistemas que especificamos", "<p>Sigas Termofusão (ABNT NBR 17247-1 e 2), Sigas Flex multicamada (ABNT NBR 16821 e ISO 17484), instalação conforme ABNT NBR 15526</p>"),
    photo=("centro-medicao-gas", "Centro de medição de gás em Sigas Termofusão, com as saídas prontas para receber os medidores"),
    body=lambda: f'''
<h2>Os dois sistemas e onde cada um entra</h2>
{spec(["Sistema", "Construção", "Diâmetros e pressão", "Onde rende mais"], [
    ["<a href=\"sigas-termofusao.html\">Sigas Termofusão</a>", "Tubo com alma de aço e capa de polietileno, unido por termofusão", "20 a 110 mm", "Prumadas, ramais principais e redes de distribuição de GN e GLP"],
    ["<a href=\"sigas-flex.html\">Sigas Flex</a>", "Multicamada PE-X / alumínio / PE-X, conexão de latão prensada (perfil B)", "16 a 32 mm, 5 bar, −20 a 60 °C", "Ramal até o ponto de consumo; liga direto ao Sigas Termofusão, sem rosca"],
])}
<h2>Da prumada ao ponto de gás</h2>
<ol class="passos quatro">
{"".join(f'<li><img src="assets/img/gas-passo-{n}.webp" width="{w}" height="{h}" alt="{a}" loading="lazy" decoding="async"><strong>{t}</strong> {x}</li>' for n, w, h, t, x, a in GAS_PASSOS)}
</ol>
<p class="small">As três primeiras fotos são de painéis demonstrativos do sistema. A quarta é de uma instalação.</p>
<h2>Por que tirar o cobre da rede de gás</h2>
<ul>
  <li><strong>Sem solda e sem selante.</strong> A rede é termofundida ou prensada, e a instalação pode começar por qualquer ponto.</li>
  <li><strong>Resistência mecânica com proteção contra corrosão.</strong> O aço dá rigidez; o polietileno protege.</li>
  <li><strong>Furto.</strong> O tubo não tem valor de sucata, então não some do canteiro.</li>
  <li><strong>Peso e custo.</strong> Mais leve e, em geral, mais econômico que o cobre.</li>
</ul>
<div class="note"><strong>Exposição ao sol.</strong> A linha amarela exposta precisa de fita aluminizada; a linha negra já tem proteção UV.</div>
<h2>Como a MYB entra</h2>
<p>Levantamento da rede a partir do projeto de gás, fornecimento do Sigas, suporte do medidor de gás nas chapas da parede hidráulica e carenagem metálica no ponto do fogão. O sistema tem aprovação Bureau Veritas (NAG E 210) e garantia do fabricante.</p>
<h2>Dúvidas frequentes</h2>
{faq([
    ("Sigas pode ser usado com GLP?", "Sim. O Sigas Termofusão atende gás natural e GLP."),
    ("Precisa de mão de obra especial?", "Precisa de instalador treinado em termofusão e prensagem, com as ferramentas do sistema. O fabricante oferece treinamento com certificado."),
    ("Qual a diferença entre o Sigas Termofusão e o Sigas Flex?", "O Termofusão é a rede principal, rígida, em diâmetros maiores. O Flex é multicamada e flexível, para levar o gás até o ponto de consumo com montagem rápida."),
])}'''),

"ar-condicionado": dict(
    title="Ar-condicionado",
    lead="Infraestrutura frigorígena em tubo multicamada para split, multi split e VRF. Substitui o cobre e entra no mesmo levantamento da água e do gás.",
    aside=("Sistema que especificamos", "<p>Sigas Air Tec: multicamada PE-RT / alumínio / PE-RT, norma ASTM F3346-19</p>"),
    photo=None,
    body=lambda: f'''
<h2>O sistema</h2>
{spec(["Característica", "Sigas Air Tec"], [
    ["Construção", "Multicamada PE-RT / alumínio / PE-RT, cor preta"],
    ["Fluidos refrigerantes", "R410A, R32, R22, R134A e R407A"],
    ["Diâmetros", "14 a 20 mm"],
    ["Pressão", "40 bar de trabalho, 45 bar no máximo"],
    ["Temperatura", "−40 a 95 °C"],
    ["Norma", "ASTM F3346-19"],
    ["Aplicações", "Split, multi split e VRF"],
])}
<h2>Por que levar o ar-condicionado para o projeto hidráulico</h2>
<p>Em empreendimentos residenciais, a infraestrutura de ar-condicionado costuma ficar para o fim, executada em cobre e com pouca padronização. Tratada como sistema de tubulação desde o projeto, ela pode ser levantada, especificada e fornecida junto com a água e o gás. Camadas, medidas e montagem estão na página do <a href="sigas-air-tec.html">Sigas Air Tec</a>.</p>
<ul>
  <li><strong>Sem cobre:</strong> mesma lógica do gás, com menos risco de furto no canteiro.</li>
  <li><strong>Especificação única:</strong> o levantamento da infraestrutura entra no mesmo pacote de engenharia.</li>
  <li><strong>Compatibilização:</strong> trajetos, shafts e pontos de espera definidos com o resto das instalações.</li>
</ul>
<div class="note"><strong>Consulte a engenharia.</strong> A viabilidade depende do equipamento e das recomendações do fabricante do ar-condicionado. A MYB avalia caso a caso a partir do projeto.</div>
<h2>Dúvidas frequentes</h2>
{faq([
    ("Serve para qualquer equipamento?", "Serve para os fluidos e as faixas de pressão e temperatura listados acima. A compatibilidade final com o equipamento deve ser conferida com o fabricante do ar-condicionado."),
    ("Por que substituir o cobre?", "Pelo mesmo motivo do gás: custo, furto e padronização. O multicamada é especificado, levantado e entregue como o restante da instalação."),
])}'''),

"industrializacao": dict(
    title="Industrialização predial",
    lead="Kits hidráulicos, paredes hidráulicas e estruturas metálicas fabricados em série por tipologia, identificados por pavimento e unidade e testados antes de sair da fábrica.",
    aside=("Na fábrica de Cajamar", "<p>Capacidade de até 20 mil kits por mês, TH Kits (kits), TH Steel (estruturas e chapas), teste de estanqueidade em cada kit</p>"),
    photo=("parede-hidraulica-estudio", "Parede hidráulica MYB: estrutura galvanizada do piso ao teto com tubulações e chapas identificadas", "kit-chuveiro-estudio", "Kit de chuveiro em PPR com misturador, montado no quadro galvanizado"),
    body=lambda: f'''
<h2>Por que industrializar</h2>
<p>Um prédio repete a mesma tipologia dezenas ou centenas de vezes. Montar cada banheiro no canteiro é repetir o mesmo trabalho, com variação de qualidade a cada andar. Na fábrica, a tipologia vira um kit montado sempre na mesma cota.</p>
<ul>
  <li><strong>Obra padronizada:</strong> o mesmo kit, a mesma cota, em todas as unidades.</li>
  <li><strong>Menos retrabalho:</strong> cada kit passa por teste de estanqueidade antes da entrega.</li>
  <li><strong>Menos resíduo:</strong> corte e montagem acontecem na fábrica, não no andar.</li>
  <li><strong>Cronograma:</strong> no andar tipo, o instalador fixa e liga.</li>
</ul>
<h2>O que sai da fábrica</h2>
{spec(["Produto", "O que é", "Onde vai"], [
    ["<a href=\"kits-hidraulicos.html#chuveiro\">Kit de chuveiro</a>", "Registro ou misturador, tubos e conexões montados em quadro, em PPR ou PERT", "Banheiros, para chuveiro elétrico ou com aquecedor"],
    ["Kit área de serviço", "Pontos de tanque e máquina de lavar montados por tipologia", "Áreas de serviço"],
    ["Kit chicote", "Sub-ramais flexíveis prontos para os pontos de consumo", "Banheiro, cozinha, lavabo, varanda"],
    ["<a href=\"parede-hidraulica.html\">Parede hidráulica</a>", "Estrutura galvanizada do piso ao teto com travessas e chapas identificadas: fixação e ponto do aquecedor, tanque, esgoto do tanque, suporte do medidor de gás", "Shafts e paredes técnicas"],
    ["<a href=\"steel-wall.html\">Steel Wall</a>", "Shaft modular bipartido que dispensa alvenaria e montantes", "Shafts hidráulicos"],
    ["Kit chassi para lavatório", "Estrutura galvanizada com registros de água fria e quente, fixada abaixo do lavatório", "Banheiros e lavabos"],
])}
<figure class="figure-wide foto-alta">{img("kits-ppr-2", "Kits de PPR verdes empilhados no galpão, prontos para expedição", "(max-width: 1080px) 100vw, 800px")}<figcaption>Lote de kits de PPR por tipologia, pronto para expedição.</figcaption></figure>
<h2>Como é a entrega</h2>
<p>Os kits são separados e identificados por pavimento e unidade. O caminhão chega com a carga na ordem da obra, junto com o restante do material de água e gás do pedido.</p>
<h2>Dúvidas frequentes</h2>
{faq([
    ("Qual o volume mínimo para valer a pena industrializar?", "Depende da repetição das tipologias. A engenharia avalia no levantamento o que compensa virar kit e o que vai como material solto."),
    ("O kit serve para drywall e para alvenaria?", "Sim. Os kits são fixados em estrutura metálica, o que facilita a instalação em drywall, e também podem ser aplicados em alvenaria."),
    ("Como sei que o kit não vaza?", "Cada kit passa por teste de estanqueidade na fábrica antes de ser liberado para entrega."),
])}'''),

"engenharia": dict(
    title="Engenharia e soluções construtivas",
    lead="Levantamento de quantitativos, compatibilização, pranchas para aprovação e desenvolvimento de soluções construtivas.",
    aside=("Para quem", "<p>Engenharia de obra, suprimentos e coordenação de instalações de construtoras, projetistas, instaladoras</p>"),
    photo=None,
    body=lambda: f'''
<h2>O que a engenharia da MYB entrega</h2>
<ul>
  <li><strong>Levantamento de quantitativos</strong> a partir do projeto hidráulico e de gás, em PDF ou DWG.</li>
  <li><strong>Definição do que industrializar:</strong> quais trechos repetitivos viram kit e quais seguem como material.</li>
  <li><strong>Pranchas por tipologia</strong> para aprovação do cliente, com cotas, itens e quantidade de kits.</li>
  <li><strong>Comparativos de custo</strong> entre o método convencional e a solução industrializada.</li>
  <li><strong>Especificação técnica</strong> de sistemas, com aplicação e norma de cada trecho.</li>
</ul>
<figure class="figure-wide prancha"><img src="assets/img/prancha-kit.webp" alt="Prancha técnica de um kit de chuveiro com cotas da estrutura, posição do registro e vistas das cantoneiras" loading="lazy" width="822" height="869"><figcaption>Trecho de uma prancha de aprovação de kit de chuveiro: estrutura, cotas e posição de cada item.</figcaption></figure>
<h2>Soluções construtivas</h2>
<p>A engenharia também desenvolve soluções sob medida. Duas já são produto: o <a href="steel-wall.html">Steel Wall</a>, shaft modular bipartido com pedido de patente depositado no INPI, e a <a href="parede-hidraulica.html">parede hidráulica</a>, com chapas específicas para cada obra.</p>
<h2>Consultoria para projetistas</h2>
<p>Para escritórios de projeto, a MYB apoia a escolha do sistema em cada trecho, a compatibilização com a industrialização e as normas aplicáveis: ABNT NBR 5626 para água fria e quente, ABNT NBR 15526 para instalação de gás, ABNT NBR 17247 e 16821 para os sistemas de gás em termoplástico.</p>
<h2>Dúvidas frequentes</h2>
{faq([
    ("O levantamento tem custo?", "O levantamento faz parte da proposta. Envie o projeto e a engenharia retorna com o que vale industrializar e o orçamento."),
    ("Em que formato envio o projeto?", "PDF ou DWG do projeto hidráulico e de gás, com a quantidade de unidades por tipologia."),
    ("Vocês atendem projetos fora de São Paulo?", "Sim, a MYB atende obras em todo o Brasil. A fábrica fica em Cajamar (SP), e a engenharia informa a logística e o prazo para cada estado."),
])}'''),
}


SEO_SEG = {
    "agua-quente": ("Água quente predial: PPR e PERT | MYB Hidráulica", "Tubulação de água quente para prédios em PPR e PERT: qual sistema usar em cada trecho, dilatação, isolamento e kits de chuveiro prontos."),
    "agua-fria": ("Água fria predial: PPR, PEX e PERT | MYB Hidráulica", "Sistemas de água fria para edifícios em PPR, PEX e PERT: classes de pressão, diâmetros, normas ABNT e kits montados por tipologia."),
    "gas": ("Tubulação de gás Sigas para prédios | MYB Hidráulica", "Rede de gás natural e GLP com Sigas Termofusão e Sigas Flex: normas, diâmetros, onde usar cada um e por que dispensar o cobre."),
    "ar-condicionado": ("Tubulação de ar-condicionado sem cobre | MYB Hidráulica", "Tubo multicamada Sigas Air Tec para split, multi split e VRF: fluidos compatíveis, pressão, temperatura e o que conferir no projeto."),
    "industrializacao": ("Industrialização de instalações prediais | MYB Hidráulica", "Kits, paredes hidráulicas e shafts montados em fábrica, testados e identificados por pavimento. Fábrica em Cajamar (SP)."),
    "engenharia": ("Engenharia de instalações prediais | MYB Hidráulica", "Levantamento de quantitativos, pranchas por tipologia, comparativo de custo e especificação de sistemas de água, gás e ar-condicionado."),
}


def build_segments():
    for slug, s in SEG_CONTENT.items():
        seg = SEGMAP[slug]
        hero = page_hero(seg[2], [("index.html", "Início"), ("index.html#sistemas", "Sistemas"), (None, s["title"])], e(s["title"]), e(s["lead"]), s["aside"][0], s["aside"][1])
        photo = ""
        if s["photo"]:
            photo = f'<figure class="figure-wide" style="margin-top:0">{img(s["photo"][0], s["photo"][1], "(max-width: 1080px) 100vw, 800px")}</figure>'
            if len(s["photo"]) > 2:  # duas fotos verticais lado a lado, inteiras
                photo = f'<figure class="figure-wide par" style="margin-top:0">{img(s["photo"][0], s["photo"][1], "(max-width: 700px) 50vw, 380px")}{img(s["photo"][2], s["photo"][3], "(max-width: 700px) 50vw, 380px")}</figure>'
            if slug == "gas":
                photo = f'<figure class="figure-wide" style="margin-top:0"><img src="assets/img/centro-medicao-gas.webp" width="890" height="556" alt="{e(s["photo"][1])}" fetchpriority="high"><figcaption>Centro de medição em Sigas Termofusão, antes da instalação dos medidores.</figcaption></figure>'
        others = "".join(f'<li><a href="{o[0]}.html">{e(o[1])}</a></li>' for o in SEGMENTS if o[0] != slug)
        body = f'''{hero}
<section class="section-tight">
  <div class="wrap content-grid">
    <article class="prose" style="--c:var({seg[2]})">
      {photo}
      {s["body"]()}
    </article>
    <div>
      {sticky("Projeto de " + s["title"].lower() + "?", "Envie o projeto em PDF ou DWG. A engenharia faz o levantamento e indica o sistema e o que vale industrializar.")}
      <nav aria-label="Outros sistemas" style="margin-top:1.5rem"><h3 style="font-size:1rem">Outros sistemas</h3><ul class="toc">{others}</ul></nav>
    </div>
  </div>
</section>'''
        page(slug, SEO_SEG[slug][0], SEO_SEG[slug][1], body, [servico(s['title'], s['lead'], slug)])


# ================================================================ STEEL WALL
def build_steel_wall():
    hero = page_hero("--eng", [("index.html", "Início"), ("produtos.html", "Produtos"), (None, "Steel Wall")],
        "Steel Wall: shaft em estrutura metálica, sem alvenaria",
        "Shaft em aço galvanizado, dividido em dois módulos que se encaixam um sobre o outro e vão do piso ao teto. Sustenta os kits hidráulicos e elétricos e recebe a placa de drywall diretamente.",
        "Pedido de patente", "<p>Depositado no INPI. Desenvolvido e fabricado pela MYB na unidade de Cajamar (SP).</p>",
        foto='<img src="assets/img/steel-wall-obra-1400.webp" width="490" height="960" alt="Steel Wall instalado no shaft de uma obra, com prumadas de esgoto e registros já no lugar" fetchpriority="high"><figcaption>Steel Wall instalado na obra, antes da placa de drywall.</figcaption>')
    body = f'''{hero}
<section class="section-tight">
  <div class="wrap content-grid">
    <article class="prose">
      <h2>O que sai da obra</h2>
      <p>No shaft convencional, a construtora compra e executa a alvenaria ou os montantes do drywall, depois veda, acaba e só então instala a hidráulica. Com o Steel Wall, a própria estrutura que segura os kits já é a estrutura da parede. Deixam de existir:</p>
      <ul>
        <li>os montantes metálicos do drywall;</li>
        <li>a fiada de blocos de alvenaria;</li>
        <li>a vedação do bloco;</li>
        <li>o acabamento de alvenaria.</li>
      </ul>
            <figure class="figure-wide">{img("steel-wall-desenho", "Desenho técnico do Steel Wall em perspectiva, vista frontal desmontada e vista lateral montada, mostrando os dois módulos", "(max-width: 1080px) 100vw, 800px")}<figcaption>À esquerda e no centro, os módulos separados, lado a lado. À direita, o conjunto montado: o menor embaixo e o maior em cima.</figcaption></figure>
      <h2>Como se monta</h2>
      <ol>
        <li>O módulo menor é apoiado no piso.</li>
        <li>O módulo maior encaixa em cima dele e vai até o teto.</li>
        <li>A estrutura é fixada no piso, na parede e no teto.</li>
        <li>A equipe de drywall aplica a placa direto na estrutura.</li>
      </ol>
      {figura_steel()}
      <h2>Como ele é</h2>
      <ul>
        <li><strong>Aço galvanizado,</strong> fabricado na fábrica de chapas da MYB (linha TH Steel).</li>
        <li><strong>Bipartido:</strong> módulo menor embaixo, maior em cima. Dividido assim, fica mais fácil de transportar, manusear e instalar.</li>
        <li><strong>Sob projeto:</strong> dimensões, travessas, painéis e pontos de ancoragem definidos para cada obra.</li>
        <li><strong>Visitável:</strong> o módulo pode ser retirado e recolocado para manutenção, sem quebra.</li>
        <li><strong>Hidráulica e elétrica:</strong> sustenta, alinha e ancora kits e componentes dos dois sistemas.</li>
      </ul>
      <figure class="figure-wide">{img("steel-wall-kits", "Desenho do Steel Wall com tubulações de água quente e fria, registros e conexões ancorados na estrutura", "(max-width: 1080px) 100vw, 800px")}<figcaption>Os mesmos módulos com tubos, registros e conexões ancorados.</figcaption></figure>
      <h2>Como se faz a manutenção</h2>
      <ol class="passos">
        <li><img src="assets/img/steel-wall-passo-1.webp" width="388" height="694" alt="Técnico agachado solta um módulo do Steel Wall" loading="lazy" decoding="async">O módulo é separado.</li>
        <li><img src="assets/img/steel-wall-passo-2.webp" width="388" height="694" alt="Técnico leva o módulo de volta ao lugar" loading="lazy" decoding="async">Depois do serviço, volta para o lugar.</li>
        <li><img src="assets/img/steel-wall-passo-3.webp" width="388" height="694" alt="Técnico encaixa o módulo de novo no conjunto" loading="lazy" decoding="async">O conjunto é encaixado de novo, sem quebrar parede.</li>
      </ol>
      <h2 id="comparativo">O comparativo de 450 unidades</h2>
      {comparativo()}
      <p>Estudo feito para uma obra real com 450 unidades: 359 com kit de chuveiro e kit de área de serviço e 91 nas versões com aquecedor. Os valores comparam o modelo com alvenaria e drywall com o modelo Steel Wall.</p>
      <div class="table-scroll"><table class="compare empilha">
        <thead><tr><th scope="col">Item</th><th scope="col" class="r">Alvenaria + drywall</th><th scope="col" class="r">Steel Wall</th></tr></thead>
        <tbody>
          <tr><th scope="row">Kits hidráulicos (industrialização)</th><td data-l="Alvenaria + drywall" class="r">R$ 182.364</td><td data-l="Steel Wall" class="r">R$ 225.789</td></tr>
          <tr><th scope="row">Alvenaria: mão de obra, 36.900 blocos e argamassa (2.934 m²)</th><td data-l="Alvenaria + drywall" class="r">R$ 269.994</td><td data-l="Steel Wall" class="r gain">eliminada</td></tr>
          <tr><th scope="row">Drywall: placa RU, parafusos, mão de obra, massa e fita</th><td data-l="Alvenaria + drywall" class="r">R$ 92.933 (1.201 m²)</td><td data-l="Steel Wall" class="r">R$ 227.033 (2.934 m²)</td></tr>
        </tbody>
        <tfoot><tr><th scope="row">Total</th><td data-l="Alvenaria + drywall" class="r">R$ 545.291</td><td data-l="Steel Wall" class="r">R$ 452.822</td></tr></tfoot>
      </table></div>
      <ul>
        <li><strong>Economia de R$ 92.469,</strong> cerca de 17%, ou perto de R$ 205 por unidade.</li>
        <li>Só na vedação do shaft, o custo caiu de R$ 362.927 para R$ 227.033, cerca de 37% a menos.</li>
        <li>O kit com estrutura custa mais por unidade (R$ 501,75 contra R$ 405,25). A conta fecha porque a alvenaria sai da obra.</li>
      </ul>
      <p class="small">O resultado varia conforme o projeto. Envie o seu para receber o comparativo da sua obra.</p>
    </article>
    <div>
      {sticky("Quer o comparativo da sua obra?", "Mande o projeto e o número de unidades por tipologia. A engenharia devolve a conta lado a lado.", "Pedir comparativo", f'<a class="btn btn-line" href="assets/docs/catalogo-tecnico-steel-wall.pdf" download aria-label="Baixar catálogo técnico Steel Wall">{I["download"]} Catálogo técnico</a>')}
    </div>
  </div>
</section>'''
    page("steel-wall", "Steel Wall: shaft modular bipartido | MYB Hidráulica",
         "Shaft modular bipartido em aço galvanizado que dispensa alvenaria e montantes. Estudo de 450 unidades: R$ 92.469 de economia, cerca de 17%.", body)


# ================================================================ PRODUTOS
PROD_GROUPS = [
    ("Linha principal", "O shaft em estrutura metálica e as peças que fecham e dão acesso às instalações.", [
        ("steel-wall-estudio", "Steel Wall", "Shaft em dois módulos empilhados, do piso ao teto, que substitui alvenaria e montantes. Pedido de patente no INPI.", "Sob projeto", "steel-wall"),
        ("tampa-shaft-estudio", "Tampa de shaft", "Fechada ou ventilada, em PVC, para inspeção e manutenção sem quebra.", "TPF001 a TPF003, TPA001 a TPA003", "tampa-de-shaft"),
        ("carenagem-plastica-estudio", "Carenagem plástica", "Em PVC, com rasgo para o esgoto na altura do projeto. Cobre os pontos de água e esgoto.", "CRP001 a CRP006", "carenagem-plastica"),
    ]),
    ("Kits hidráulicos", "TH Kits. Montados por tipologia, em PPR ou PERT, testados antes da entrega.", [
        ("kit-chuveiro-estudio", "Kit de chuveiro", "Registro ou misturador montados em quadro metálico. Versões para chuveiro elétrico e com aquecedor, para drywall ou alvenaria.", "PPR (CH001 a CH010), PERT (CH011 a CH020)"),
        ("kits-ppr", "Kit área de serviço", "Pontos de tanque e máquina de lavar na cota do projeto, com as chapas de fixação que a obra precisa.", "Sob projeto, por tipologia"),
        ("chicote", "Kit chicote", "Sub-ramais flexíveis prontos para banho, cozinha, lavabo, varanda gourmet, filtro e geladeira.", "CHT001 a CHT012"),
        ("kits-registros", "Travessas", "Travessas de registro geral, vaso, ducha higiênica e lavatório, e travessas sob encomenda.", "TR001 a TR009"),
    ]),
    ("Estruturas metálicas", "TH Steel. Fabricadas na unidade de chapas da MYB em Cajamar.", [
        ("parede-hidraulica-estudio", "Parede hidráulica", "Estrutura galvanizada do piso ao teto com travessas e chapas identificadas: aquecedor, tanque, esgoto do tanque, medidor de gás.", "Sob projeto"),
        ("chassi-lavatorio-estudio", "Kit chassi para lavatório", "Estrutura galvanizada com registros de água fria e quente, fixada na parede abaixo do lavatório.", "Recebe carenagem metálica ou plástica"),
    ]),
    ("Acabamento", "Peças que cobrem kits e pontos, com acesso para manutenção.", [
        ("carenagem-metalica", "Carenagem metálica para lavatório", "Caixa com furos para esgoto, água fria e água quente, que cobre o kit chassi.", "Linha CRM"),
        ("carenagem-pia", "Carenagem da pia da cozinha", "Cobre os pontos de esgoto, água fria e água quente da pia.", "Sob tipologia"),
    ]),
]



def prod_nome(i):
    return f'<a href="{i[4]}.html">{e(i[1])}</a>' if len(i) > 4 else e(i[1])


def build_tampa():
    hero = page_hero(None, [("index.html", "Início"), ("produtos.html", "Produtos"), (None, "Tampas de shaft")], "Tampa de shaft para manutenção sem quebra",
        "Tampas de inspeção em PVC branco, fechadas ou ventiladas. O técnico abre, chega ao registro e fecha, sem mexer no revestimento.",
        foto='<img src="assets/img/painel-tampa.webp" width="893" height="900" alt="Tampa de shaft fechada de 500 por 300 mm e tampa ventilada de 300 por 200 mm" fetchpriority="high"><figcaption>Fechada e ventilada. Ilustração 3D.</figcaption>')
    body = f'''{hero}
<section class="section-tight">
  <div class="wrap content-grid">
    <article class="prose">
      <h2>Modelos e medidas</h2>
      {spec(["Código", "Modelo", "Medida"], [
        ["TPF001", "Fechada", "300 × 200 mm"], ["TPF002", "Fechada", "500 × 300 mm"], ["TPF003", "Fechada", "Sob encomenda"],
        ["TPA001", "Ventilada", "300 × 200 mm"], ["TPA002", "Ventilada", "500 × 300 mm"], ["TPA003", "Ventilada", "Sob encomenda"],
      ])}
      <figure class="figure-wide"><img src="assets/img/tampa-fechada.webp" width="1320" height="1013" alt="Tampa de inspeção fechada em plástico branco, vista de frente" loading="lazy" decoding="async"><figcaption>Tampa fechada, vista de frente.</figcaption></figure>
      <h2>Fechada ou ventilada</h2>
      <p>A fechada serve para acessar registros, conexões e pontos de inspeção. A ventilada tem aberturas para a passagem de ar. Quando o shaft recebe gás, a área de ventilação precisa ser conferida no projeto, conforme a norma e a concessionária.</p>
      <h2>Tampa em aço, sob medida</h2>
      <p>Para vãos fora do padrão, a MYB também faz tampas em chapa de aço de 1,0 a 2,0 mm, com pintura eletrostática, na medida do projeto.</p>
      <h2>Dúvidas frequentes</h2>
      {faq([
        ("Qual tamanho escolher?", "Depende do que fica atrás da tampa. Um registro isolado pede uma abertura menor. Um conjunto de registros pede a de 500 × 300 mm ou uma sob encomenda."),
        ("Tampa de shaft ou Steel Wall?", "A tampa dá acesso a um ponto. No Steel Wall, o módulo sai inteiro e abre o shaft. A mesma obra pode usar os dois."),
        ("O que preciso enviar para orçar?", "A quantidade de unidades, a medida do vão e se a tampa é fechada ou ventilada. Com o projeto em PDF ou DWG, a engenharia faz o levantamento."),
      ])}
    </article>
    <div>{sticky("Orçar tampas de shaft", "Mande o projeto ou a lista com medidas e quantidades.")}
      <nav aria-label="Produtos relacionados" style="margin-top:1.5rem"><h3 style="font-size:1rem">Veja também</h3><ul class="toc"><li><a href="steel-wall.html">Steel Wall</a></li><li><a href="carenagem-plastica.html">Carenagens plásticas</a></li><li><a href="guia-shaft-visitavel.html">Shaft visitável</a></li></ul></nav></div>
  </div>
</section>'''
    page("tampa-de-shaft", "Tampa de shaft fechada e ventilada | MYB Hidráulica",
         "Tampa de shaft em PVC, fechada ou ventilada, de 300 × 200 e 500 × 300 mm ou sob medida. Acesso para manutenção sem quebrar a parede.", body,
         [servico("Tampas de shaft", "Tampas de inspeção para shaft, fechadas e ventiladas, em medidas padrão e sob encomenda.", "tampa-de-shaft")], foto="tampa-shaft-estudio")


def build_carenagem():
    hero = page_hero(None, [("index.html", "Início"), ("produtos.html", "Produtos"), (None, "Carenagens plásticas")], "Carenagem plástica para lavatório e cozinha",
        "Peça em PVC branco que cobre os registros e os pontos de água e esgoto embaixo da cuba e entrega o acabamento pronto.",
        foto='<img src="assets/img/painel-carenagem.webp" width="515" height="1100" alt="Carenagem plástica branca para lavatório, com rasgo para o esgoto" fetchpriority="high"><figcaption>Carenagem para lavatório. Ilustração 3D.</figcaption>')
    body = f'''{hero}
<section class="section-tight">
  <div class="wrap content-grid">
    <article class="prose">
      <figure class="figure-wide par" style="margin-top:0">{img("carenagem-lavatorio-1", "Carenagem plástica para lavatório vista de lado", "(max-width: 700px) 50vw, 380px")}{img("carenagem-lavatorio-3", "Carenagem plástica larga, com rasgo para o esgoto e furo lateral", "(max-width: 700px) 50vw, 380px")}<figcaption>Duas larguras. A da direita tem também um furo lateral.</figcaption></figure>
      <h2>Como ela é</h2>
      <ul>
        <li><strong>Rasgo para o esgoto:</strong> na altura que o projeto pedir, com ajuste na instalação.</li>
        <li><strong>Várias larguras:</strong> conforme a cuba e os pontos que ela precisa cobrir.</li>
        <li><strong>Por cima do kit chassi:</strong> o <a href="kits-hidraulicos.html#lavatorio">kit chassi</a> leva os registros de água fria e quente, e a carenagem fecha o conjunto.</li>
      </ul>
      <h2>Modelos em PVC</h2>
      {spec(["Código", "Onde vai"], [
        ["CRP001", "Lavatório"], ["CRP002", "Cozinha"], ["CRP003", "Cozinha com cuba dupla"], ["CRP004", "Lavabo"], ["CRP005", "Área gourmet"], ["CRP006", "Standard"], ["CR008", "Especiais, sob encomenda"],
      ])}
      <p>Quem prefere metal encontra os mesmos usos na linha CRM, em chapa galvanizada com pintura.</p>
      <h2>Dúvidas frequentes</h2>
      {faq([
        ("A carenagem é a mesma coisa que tampa de shaft?", "Não. A carenagem cobre os pontos embaixo da cuba. A tampa fecha a abertura de inspeção do shaft."),
        ("Dá para fazer sob medida?", "Sim. Largura, altura e recortes seguem o projeto."),
        ("O que preciso enviar para orçar?", "O número de unidades e o detalhe da bancada, com a altura da cuba e a posição da água e do esgoto."),
      ])}
    </article>
    <div>{sticky("Orçar carenagens", "Mande o detalhe da bancada e a quantidade de unidades.")}
      <nav aria-label="Produtos relacionados" style="margin-top:1.5rem"><h3 style="font-size:1rem">Veja também</h3><ul class="toc"><li><a href="kits-hidraulicos.html#lavatorio">Kit chassi para lavatório</a></li><li><a href="tampa-de-shaft.html">Tampas de shaft</a></li><li><a href="steel-wall.html">Steel Wall</a></li></ul></nav></div>
  </div>
</section>'''
    page("carenagem-plastica", "Carenagem plástica para lavatório | MYB Hidráulica",
         "Carenagem plástica em PVC para lavatório, lavabo, cozinha e área gourmet. Cobre registros, água e esgoto, em várias larguras ou sob medida.", body,
         [servico("Carenagens plásticas", "Carenagens em PVC para lavatório, cozinha, lavabo e área gourmet.", "carenagem-plastica")], foto="carenagem-plastica-estudio")


def build_produtos():
    hero = page_hero(None, [("index.html", "Início"), (None, "Produtos")], "Produtos",
        "O que a MYB fabrica e o que fornece. Os kits e as estruturas são feitos sob projeto; os sistemas de tubulação são da Tecnofluidos, que a MYB representa.",
        "Não achou o que procura?", f'<p>Muito do que a MYB fabrica é sob encomenda. <a href="contato.html">Envie o projeto</a> e a engenharia propõe a solução.</p>')
    groups = []
    for title, sub, items in PROD_GROUPS:
        cards = "".join(f'<article class="prod">{img(i[0], i[1], "(max-width: 620px) 100vw, (max-width: 900px) 50vw, 33vw")}<h3>{prod_nome(i)}</h3><p>{e(i[2])}</p><span class="meta">{e(i[3])}</span></article>' for i in items)
        groups.append(f'<section class="prod-group"><header><h2>{e(title)}</h2><p>{e(sub)}</p></header><div class="prod-list n{len(items)}">{cards}</div></section>')
    body = f'''{hero}
<section class="section">
  <div class="wrap">
    {"".join(groups)}
    <section class="prod-group">
      <header><h2>Sistemas de tubulação</h2><p>A MYB é representante Tecnofluidos. Estas são as linhas que especificamos e fornecemos com o restante do material da obra.</p></header>
      {grade_linhas()}
      <p><a class="btn btn-line" href="materiais.html">{I["download"]} Baixar catálogos</a> <a class="btn btn-line" href="certificacoes-e-normas.html">Ver certificações</a></p>
    </section>
  </div>
</section>'''
    page("produtos", "Produtos: kits, estruturas e sistemas | MYB Hidráulica",
         "Kits hidráulicos, Steel Wall, parede hidráulica, chassi, carenagens e sistemas de tubulação em PPR, PERT, Sigas e Duratop.", body)


# ================================================================ LINHAS TECNOFLUIDOS
def tf(nome, alt, eager=False):
    """Foto do fabricante, sempre inteira, com a medida real do arquivo."""
    from PIL import Image
    w, h = Image.open(os.path.join(ROOT, "assets/img/tf", nome + ".webp")).size
    carga = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    return f'<img src="assets/img/tf/{nome}.webp" width="{w}" height="{h}" alt="{e(alt)}" {carga}>'


def grade_linhas():
    return '<ul class="linhas">' + "".join(f'<li><a href="{l["slug"]}.html"><span class="foto">{tf(l["foto"], l["alt"])}</span><h3>{e(l["nome"])}</h3><p>{e(l["resumo"])}</p><span class="meta">{e(l["meta"])}</span></a></li>' for l in LINHAS) + "</ul>"


def lista_manuais():
    """[(nome, url, linha)], sem repetir o mesmo PDF."""
    vistos = {}
    for l in LINHAS:
        for nome, arq in l["docs"]:
            vistos.setdefault(arq, (nome, PDF + arq, l["nome"]))
    return list(vistos.values())


def manuais():
    return "".join(f'<li><a href="{u}" target="_blank" rel="noopener">{e(n)}</a><span>{e(l)}</span></li>' for n, u, l in lista_manuais())


def build_linhas():
    for l in LINHAS:
        hero = page_hero(l["cor"], [("index.html", "Início"), ("linhas-tecnofluidos.html", "Linhas Tecnofluidos"), (None, l["nome"])], e(l["titulo"]), e(l["lead"]), l["aside"][0], l["aside"][1], foto=tf(l["foto"], l["alt"], True))
        b = ["<h2>Para que serve</h2>", l["uso"]]
        if l.get("fases"):
            b.append('<h2>O que acontece dentro do tubo</h2><ol class="passos quatro fases">' + "".join(f"<li>{tf(f, 'Corte do ralo e do tubo. ' + x)}<strong>{t}</strong> {x}</li>" for f, t, x in l["fases"]) + "</ol>")
        if l["tabela"]:
            b.append(spec(*l["tabela"]))
        b.append("<h2>Ficha técnica</h2>" + spec(["Item", l["nome"]], l["ficha"]))
        if l["figuras"]:
            b.append(f'<div class="figuras n{len(l["figuras"])}">' + "".join(f"<figure>{tf(f, a)}<figcaption>{e(c)}</figcaption></figure>" for f, a, c in l["figuras"]) + "</div>")
        if l["pecas"]:
            b.append('<h2>Peças da linha</h2><ul class="pecas">' + "".join(f"<li>{tf(f, l['nome'] + ': ' + n.lower())}<span>{e(n)}</span></li>" for f, n in l["pecas"]) + "</ul>")
        if l["passos"]:
            b.append("<h2>Como se instala</h2><ol>" + "".join(f"<li>{e(x)}</li>" for x in l["passos"]) + "</ol>")
            if l.get("passos_nota"):
                b.append(f'<div class="note">{e(l["passos_nota"])}</div>')
        if l["video"]:
            b.append(f'<p><a class="btn btn-line" href="{YT}{l["video"][0]}" target="_blank" rel="noopener">Ver o vídeo: {e(l["video"][1])}</a></p>')
        if l["extra"]:
            t, txt, head, rows = l["extra"]
            b.append(f"<h2>{e(t)}</h2>{txt}" + (spec(head, rows) if rows else ""))
        b.append(f"<h2>Onde a MYB entra</h2>{l['myb']}<h2>Dúvidas frequentes</h2>{faq(l['faq'])}")
        refs = [f'<li><a href="{PDF}{a}" target="_blank" rel="noopener">{e(n)} (PDF)</a></li>' for n, a in l["docs"]]
        if l["guia"]:
            refs.append(f'<li><a href="{l["guia"][0]}.html">{e(l["guia"][1])}</a></li>')
        refs += [f'<li><a href="{x}.html">Sistema de {SEGMAP[x][1].lower()}</a></li>' for x in l["sistemas"]]
        refs.append('<li><a href="certificacoes-e-normas.html">Certificações e normas</a></li>')
        outras = "".join(f'<li><a href="{o["slug"]}.html">{e(o["nome"])}</a></li>' for o in LINHAS if o is not l)
        body = f'''{hero}
<section class="section-tight">
  <div class="wrap content-grid">
    <article class="prose" style="--c:var({l["cor"]})">
      {"".join(b)}
      <p class="small">Fotos, dados técnicos e garantias: Tecnofluidos. Vale sempre a versão do manual em vigor.</p>
    </article>
    <div>
      {sticky("Precisa de " + l["nome"] + "?", "Envie o projeto em PDF ou DWG. A engenharia faz o quantitativo e devolve a proposta com o material da obra.")}
      <nav aria-label="Manuais e páginas relacionadas" class="lateral"><h2>Manuais e referências</h2><ul class="toc">{"".join(refs)}</ul></nav>
      <nav aria-label="Outras linhas" class="lateral"><h2>Outras linhas</h2><ul class="toc">{outras}</ul></nav>
    </div>
  </div>
</section>'''
        page(l["slug"], l["seo"][0], l["seo"][1], body, [servico("Fornecimento de " + l["nome"], l["lead"], l["slug"])])
    hero = page_hero(None, [("index.html", "Início"), ("produtos.html", "Produtos"), (None, "Linhas Tecnofluidos")], "Linhas Tecnofluidos para a obra inteira",
        "A MYB é fabricante de chapas metálicas e representante Tecnofluidos. Além de tampas, shafts e kits, fornecemos os sistemas de água, gás, ar-condicionado, esgoto e drenagem.",
        "Certificados do fabricante", '<p>ABNT, Bureau Veritas, DVGW e aprovações de Corpo de Bombeiros e concessionárias. <a href="certificacoes-e-normas.html">Ver a lista</a>.</p>')
    lk = {l["slug"]: f'<a href="{l["slug"]}.html">{l["nome"]}</a>' for l in LINHAS}
    body = f'''{hero}
<section class="section">
  <div class="wrap">
    <h2 class="visually-hidden">Todas as linhas</h2>
    {grade_linhas()}
  </div>
</section>
<section class="section bg-aco">
  <div class="wrap">
    <div class="section-head"><h2>Qual linha entra em cada parte do prédio</h2><p>Um resumo para começar a especificação. O projeto confirma diâmetros e classes.</p></div>
    {spec(["Trecho", "Linha", "Por quê"], [
        ["Prumada e barrilete de água", lk["acqua-system-ppr"], "Rígido, com a junta fundida"],
        ["Ramal de água no drywall", lk["acqua-system-flex-pert"], "Curva a frio e usa menos conexões"],
        ["Prumada de gás e centro de medição", lk["sigas-termofusao"], "Aço com polietileno, até 110 mm"],
        ["Ramal de gás na unidade", lk["sigas-flex"], "Monta tudo e prensa no final"],
        ["Infraestrutura de ar-condicionado", lk["sigas-air-tec"], "Sem cobre e sem solda"],
        ["Esgoto do prédio", lk["duratop"], "Sem cola, com versão acústica"],
        ["Chuva em grande cobertura", lk["duratop-sifonix"], "Menos ralos e coletor sem inclinação"],
        ["Fixação de água e esgoto", lk["demafix"], "Ponto fixo e deslizante na mesma peça"],
        ["Rede externa enterrada", lk["polytherm"], "PEAD até 710 mm"]])}
  </div>
</section>'''
    page("linhas-tecnofluidos", "Representante Tecnofluidos: todas as linhas | MYB",
         "A MYB é representante Tecnofluidos: Acqua System PPR e PERT, Sigas para gás e ar-condicionado, Duratop, Sifonix, Demafix e Polytherm.", body,
         [servico("Fornecimento das linhas Tecnofluidos", "Sistemas de tubulação para água, gás, ar-condicionado, esgoto e drenagem.", "linhas-tecnofluidos")])


def build_certificacoes():
    hero = page_hero(None, [("index.html", "Início"), ("linhas-tecnofluidos.html", "Linhas Tecnofluidos"), (None, "Certificações e normas")], "Certificações e normas dos sistemas",
        "Os documentos que a construtora pede para aprovar o material: certificados, normas de cada linha e aprovações dos órgãos.",
        "Precisa das cópias?", f'<p>Peça pelo <a href="{wa("Olá! Preciso dos certificados da linha:")}" target="_blank" rel="noopener">WhatsApp</a> dizendo a linha e a obra.</p>')
    ufs = ["São Paulo", "Paraná", "Mato Grosso do Sul", "Alagoas", "Rio Grande do Sul", "Sergipe", "Piauí", "Rio Grande do Norte", "Espírito Santo"]
    conc = ["Comgás", "CEG", "CEGÁS", "Bahiagás", "Sulgás", "Compagás", "Copergás", "Algás", "Ultragaz"]
    ppr, pert, sigast, sigasf, air, dura = [f'<a href="{l["slug"]}.html">{l["nome"]}</a>' for l in LINHAS[:6]]
    refs = "".join(f'<li><a href="{u}" target="_blank" rel="noopener">{e(n)} (PDF)</a></li>' for n, u, _ in lista_manuais())
    body = f'''{hero}
<section class="section-tight">
  <div class="wrap content-grid">
    <article class="prose">
      <h2>Certificados</h2>
      <p>Os certificados abaixo pertencem ao fabricante e à Tecnofluidos. Os da ABNT valem até 5 de dezembro de 2027.</p>
      {spec(["Linha", "Certificado", "O que cobre"], [
        [ppr, "ABNT 292.001/24 e 292.002/24", "Tubos e conexões de PPR, conforme a ABNT NBR 15813-1"],
        [sigast, "ABNT 168.006/24", "Marca de segurança do sistema aço e polietileno para gás natural e GLP"],
        [sigast, "Bureau Veritas BVA/GN/0010-19", "Sistema de tubulação para gás"],
        [sigasf, "DVGW VP 632-B1 e VP 625-B1", "Tubo multicamada e conexões para gás"],
        [dura, "Ensaio Fraunhofer IBP", "Ruído do Duratop XR: 7 dB a 1 L/s"]])}
      <h2>Normas por linha</h2>
      {spec(["Linha", "Norma do produto", "Garantia do fabricante"], [
        [ppr, "ABNT NBR 15813, partes 1 e 2", "Conforme o certificado"], [pert, "ISO 22391", "50 anos, com apólice de seguro"], [sigast, "ABNT NBR 17247-1 e 2", "50 anos, com seguro de US$ 500 mil"],
        [sigasf, "ABNT NBR 16821 e ISO 17484", "30 anos"], [air, "ASTM F3346-19", "20 anos"], [dura, "IRAM 13476, partes 1 e 2, com anel EN 681-1", "Conforme o certificado"]])}
      <p>Na instalação, valem a ABNT NBR 5626 para água fria e quente e a ABNT NBR 15526 para gás.</p>
      <h2>Aprovações para gás</h2>
      <p>O fabricante informa aprovações do Sigas nestes órgãos. Cada estado e cada concessionária atualiza as próprias regras, então confirme a exigência do seu projeto antes de comprar.</p>
      <div class="aprova">
        <div><h3>Corpo de Bombeiros</h3><ul>{"".join(f"<li>{x}</li>" for x in ufs)}</ul></div>
        <div><h3>Concessionárias e distribuidoras</h3><ul>{"".join(f"<li>{x}</li>" for x in conc)}</ul></div>
      </div>
      <h2>O que mantém a garantia</h2>
      <ul>
        <li>Usar tubo, conexão e válvula da mesma linha.</li>
        <li>Seguir o manual, com instalador treinado no sistema.</li>
        <li>Fazer o ensaio de pressão ou estanqueidade antes de fechar a parede.</li>
        <li>Avisar o defeito em até 30 dias, prazo que consta nos manuais do Flex e do Air Tec.</li>
      </ul>
    </article>
    <div>
      {sticky("Vai homologar o material?", "Envie o projeto e a lista de documentos que a construtora exige. A engenharia responde linha por linha.")}
      <nav aria-label="Manuais do fabricante" class="lateral"><h2>Manuais do fabricante</h2><ul class="toc">{refs}</ul></nav>
    </div>
  </div>
</section>'''
    page("certificacoes-e-normas", "Certificações e normas: PPR, Sigas e Duratop | MYB",
         "Certificados ABNT, Bureau Veritas e DVGW, normas de cada linha, garantias do fabricante e aprovações de Bombeiros e concessionárias de gás.", body)


# ================================================================ KITS HIDRÁULICOS
def build_kits():
    hero = page_hero(None, [("index.html", "Início"), ("produtos.html", "Produtos"), (None, "Kits hidráulicos")], "Kits hidráulicos industrializados para construtoras",
        "Conjuntos de tubos, conexões e registros montados em fábrica, na cota do projeto, e testados antes de ir para a obra. A MYB produz em PPR e em PERT.",
        "Para orçar", "<p>Projeto hidráulico em PDF ou DWG e o número de unidades de cada tipologia.</p>")
    body = f'''{hero}
<section class="section-tight">
  <div class="wrap content-grid">
    <article class="prose">
      <figure class="figure-wide" style="margin-top:0">{img("kits-registros-larga", "Fileiras de kits hidráulicos com registros no galpão da MYB", "(max-width: 1080px) 100vw, 800px")}<figcaption>Lote de kits com registros aguardando expedição.</figcaption></figure>
      <h2>Quais kits a MYB fabrica</h2>
      {spec(["Kit", "O que vem montado", "Códigos do catálogo"], [
        ["Chuveiro em PPR", "Registro ou misturador em quadro metálico, união por termofusão", "CH001 a CH010"],
        ["Chuveiro em PERT", "Mesma função, com tubo flexível e união mecânica", "CH011 a CH020"],
        ["Travessas", "Registro geral, vaso, ducha higiênica e lavatório", "TR001 a TR009"],
        ["Chassi", "Estrutura com pontos de lavatório, cozinha, lavabo, varanda, lava-louça e geladeira", "CHS001 a CHS010"],
        ["Chicote", "Sub-ramais flexíveis para banho, cozinha, lavabo, varanda, filtro e geladeira", "CHT001 a CHT012"],
        ["Área de serviço", "Pontos de tanque e máquina de lavar", "Sob projeto"],
      ])}
      <h2 id="chuveiro">Kit de chuveiro</h2>
      <p>O quadro galvanizado já traz os registros ou o misturador e a subida para o ponto do chuveiro. Há versões para chuveiro elétrico e para aquecedor, em drywall ou alvenaria.</p>
      <figure class="figure-wide foto-alta">{img("kit-chuveiro-estudio", "Kit de chuveiro em PPR verde com misturador, montado em quadro galvanizado", "(max-width: 700px) 100vw, 420px")}<figcaption>Kit de chuveiro em PPR com misturador.</figcaption></figure>
      <h2 id="lavatorio">Kit chassi para lavatório</h2>
      <p>Estrutura galvanizada com os registros de água fria e quente, fixada na parede abaixo do lavatório. Uma carenagem metálica ou plástica cobre o conjunto e dá o acabamento.</p>
      <figure class="figure-wide par">{img("chassi-lavatorio-estudio", "Kit chassi para lavatório com registros", "(max-width: 700px) 50vw, 380px")}{img("carenagem-metalica", "Carenagem metálica branca com furos para esgoto e água", "(max-width: 700px) 50vw, 380px")}<figcaption>O kit chassi e a carenagem metálica que vai por cima.</figcaption></figure>
      <h2>PPR ou PERT no kit</h2>
      {spec(["", "PPR", "PERT"], [
        ["Tubo", "Rígido", "Flexível"],
        ["União", "Termofusão a 260 °C", "Anel deslizante ou crimpagem"],
        ["Diâmetros", "20 a 160 mm", "16 a 32 mm"],
        ["Onde costuma entrar", "Prumadas e kits de geometria fixa", "Ramais dentro do drywall e chicotes"],
      ])}
      <p>Muitos projetos usam os dois: PPR até o kit e PERT do kit ao ponto de consumo, ligados por adaptador de transição. O <a href="guia-ppr-pex-pert.html">guia de PPR, PEX e PERT</a> explica a escolha.</p>
      <h2>Como o kit chega na obra</h2>
      <p>Os kits saem identificados por pavimento e unidade, depois do teste de estanqueidade. O restante do material de água e gás pode ir no mesmo pedido.</p>
      <h2>Dúvidas frequentes</h2>
      {faq([
        ("Quando compensa usar kit hidráulico?", "Quando a mesma tipologia se repete. No levantamento, a engenharia indica o que compensa industrializar e o que segue como material solto."),
        ("O kit serve para drywall e alvenaria?", "Sim. A estrutura metálica facilita a fixação em drywall, e os kits também podem ser aplicados em alvenaria."),
        ("Dá para mudar a cota ou os pontos?", "Sim. O kit é feito a partir do seu projeto, e cada tipologia tem uma prancha para aprovação antes da produção."),
        ("O kit custa mais que o material solto?", "Pode custar. A conta certa inclui mão de obra no andar, perda de material, retrabalho e prazo."),
      ])}
    </article>
    <div>{sticky("Orçar kits", "Envie o projeto e o número de unidades por tipologia. A engenharia devolve o levantamento e a proposta.")}
      <nav aria-label="Produtos relacionados" style="margin-top:1.5rem"><h3 style="font-size:1rem">Veja também</h3><ul class="toc"><li><a href="parede-hidraulica.html">Parede hidráulica</a></li><li><a href="steel-wall.html">Steel Wall</a></li><li><a href="industrializacao.html">Industrialização predial</a></li><li><a href="guia-kit-hidraulico.html">Kit ou montagem no andar</a></li></ul></nav></div>
  </div>
</section>'''
    page("kits-hidraulicos", "Kits hidráulicos industrializados | MYB Hidráulica",
         "Kits hidráulicos em PPR e PERT para construtoras: chuveiro, lavatório, área de serviço, travessas e chicotes, montados por tipologia e testados em fábrica.", body,
         [servico("Kits hidráulicos industrializados", "Fabricação de kits hidráulicos em PPR e PERT por tipologia, com teste de estanqueidade.", "kits-hidraulicos")])


# ================================================================ PAREDE HIDRÁULICA
def build_parede():
    hero = page_hero(None, [("index.html", "Início"), ("produtos.html", "Produtos"), (None, "Parede hidráulica")], "Parede hidráulica pronta para drywall",
        "Estrutura galvanizada do piso ao teto com tubos, registros e chapas de fixação já na posição. Cada travessa sai da fábrica com etiqueta que diz o que ela recebe.",
        "Sob projeto", "<p>As chapas mudam conforme a obra: aquecedor, tanque, esgoto do tanque, medidor de gás.</p>")
    body = f'''{hero}
<section class="section-tight">
  <div class="wrap content-grid">
    <article class="prose">
      <figure class="figure-wide par" style="margin-top:0">{img("parede-hidraulica", "Parede hidráulica MYB vista inteira, com tubos vermelhos e azuis", "(max-width: 700px) 50vw, 380px")}{img("parede-hidraulica-lateral", "Parede hidráulica MYB vista do outro lado, com as travessas identificadas", "(max-width: 700px) 50vw, 380px")}<figcaption>A parede hidráulica inteira, vista dos dois lados.</figcaption></figure>
      <h2>O que ela reúne</h2>
      <ul>
        <li>Fixação e ponto do aquecedor</li>
        <li>Fixação e ponto do tanque, com o esgoto</li>
        <li>Suporte do medidor de gás, quando o projeto pede</li>
        <li>Registros e tubulação de água fria e quente</li>
      </ul>
      <h2>Parede hidráulica e Steel Wall são produtos diferentes</h2>
      {spec(["", "Parede hidráulica", "Steel Wall"], [
        ["Função", "Reúne pontos e fixações numa estrutura pronta", "Forma o próprio shaft, no lugar da alvenaria"],
        ["Construção", "Estrutura galvanizada com travessas e chapas", "Dois módulos galvanizados empilhados: o menor no piso, o maior até o teto"],
        ["Manutenção", "Acesso definido no projeto", "O módulo pode ser retirado e recolocado"],
      ])}
      <p>A mesma obra pode usar os dois. Veja o <a href="steel-wall.html">Steel Wall e o estudo de custo com 450 unidades</a>.</p>
      <h2>Dúvidas frequentes</h2>
      {faq([
        ("A parede hidráulica já vem testada?", "Sim. As tubulações passam por teste de estanqueidade na fábrica antes da entrega."),
        ("As chapas são padronizadas?", "Não. Quantidade, altura e função de cada chapa seguem o projeto da obra."),
        ("O que preciso enviar para orçar?", "O projeto hidráulico em PDF ou DWG, com aquecedor, tanque e medidor definidos, e o número de unidades."),
      ])}
    </article>
    <div>{sticky("Orçar parede hidráulica", "Mande o projeto da área de serviço ou do shaft. A engenharia devolve a prancha para aprovação.")}
      <nav aria-label="Produtos relacionados" style="margin-top:1.5rem"><h3 style="font-size:1rem">Veja também</h3><ul class="toc"><li><a href="kits-hidraulicos.html">Kits hidráulicos</a></li><li><a href="steel-wall.html">Steel Wall</a></li><li><a href="guia-shaft-visitavel.html">Shaft visitável</a></li></ul></nav></div>
  </div>
</section>'''
    page("parede-hidraulica", "Parede hidráulica pronta para drywall | MYB Hidráulica",
         "Parede hidráulica em estrutura galvanizada do piso ao teto, com tubos, registros e chapas de aquecedor, tanque e medidor na posição do projeto.", body,
         [servico("Parede hidráulica", "Estrutura galvanizada com tubulação, registros e chapas de fixação montadas em fábrica.", "parede-hidraulica")], foto="parede-hidraulica")


# ================================================================ GUIAS
# slug: (título SEO, descrição, resposta curta, corpo, [relacionados])
def guias():
    return {
"guia-ppr-pex-pert": ("PPR, PEX ou PERT: qual usar em prédios | MYB Hidráulica", "Compare PPR, PEX e PERT para água quente e fria em edifícios: união, diâmetros, pressão, normas e o trecho em que cada tubo rende mais.",
"Use PPR onde a geometria é fixa, como prumadas, barriletes e kits rígidos. Use PEX ou PERT nos ramais que correm dentro do drywall até o ponto de consumo. Os dois grupos convivem na mesma obra, ligados por adaptador de transição.",
f'''<h2>Comparação direta</h2>
{spec(["", "PPR", "PEX (PE-Xa)", "PERT (PE-RT tipo II)"], [
    ["Tubo", "Rígido, em barras", "Flexível, em rolos", "Flexível, em rolos"],
    ["União", "Termofusão a 260 °C", "Mecânica", "Mecânica: anel deslizante ou crimpagem"],
    ["Diâmetros", "20 a 160 mm", "16 a 32 mm", "16 a 32 mm"],
    ["Raio mínimo de curva", "Não se aplica: usa conexão", "6 vezes o diâmetro", "5 vezes o diâmetro"],
    ["Referência", "PN12, PN20 e PN25", "ABNT NBR 15939", "ISO 22391; 10 bar na água fria e 6 bar a 70 °C"],
])}
<h2>Na prumada e no barrilete</h2>
<p>O PPR leva vantagem nos diâmetros maiores e na rigidez. O PN12 é só para água fria. Onde passa água quente, a especificação é PN20 ou PN25.</p>
<h2>No ramal dentro da unidade</h2>
<p>O tubo flexível vai do registro ao ponto sem conexão no meio do caminho. Isso reduz mão de obra e pontos de união escondidos na parede.</p>
<h2>O que não fazer</h2>
<ul><li>Não termofundir PPR com PEX ou PERT. A ligação é por adaptador de transição.</li><li>Não deixar nenhum dos três exposto ao sol sem proteção.</li><li>Não abrir rosca no tubo de PPR para ligar registro metálico.</li></ul>''', ["agua-quente", "agua-fria", "kits-hidraulicos"]),

"guia-termofusao-ppr": ("Termofusão de PPR: como funciona | MYB Hidráulica", "Como a termofusão une tubo e conexão de PPR a 260 °C, quais cuidados tomar na execução e o que conferir antes de fechar a parede.",
"Na termofusão, tubo e conexão de PPR são aquecidos juntos a cerca de 260 °C e encaixados ainda quentes. Ao esfriar, viram uma peça só. A junta não leva cola, rosca nem anel de vedação.",
'''<h2>Os passos da junta</h2>
<ol><li>Cortar o tubo no esquadro e limpar as pontas.</li><li>Marcar a profundidade de encaixe.</li><li>Aquecer tubo e conexão ao mesmo tempo, pelo tempo indicado para o diâmetro.</li><li>Encaixar alinhado, sem girar.</li><li>Esperar o resfriamento antes de mover a peça ou pressurizar.</li></ol>
<p>Os tempos de aquecimento e resfriamento mudam com o diâmetro. Siga a tabela do fabricante do tubo.</p>
<h2>O que conferir antes de fechar a parede</h2>
<ul><li>Junta alinhada e com cordão uniforme em volta.</li><li>Pontos fixos e deslizantes nos trechos de água quente, por causa da dilatação.</li><li>Peça de transição em toda ligação com registro ou metal.</li><li>Teste de estanqueidade feito e registrado.</li></ul>
<h2>Na fábrica ou no andar</h2>
<p>A junta é a mesma. Na bancada, o instalador trabalha com gabarito e luz, e o kit é testado antes de sair. Em trechos longos e prumadas, a termofusão continua sendo feita na obra.</p>''', ["agua-quente", "kits-hidraulicos", "guia-ppr-pex-pert"]),

"guia-gas-sem-cobre": ("Tubulação de gás sem cobre: Sigas | MYB Hidráulica", "Como funciona a rede de gás em Sigas Termofusão e Sigas Flex: composição, normas ABNT, diâmetros e onde usar cada um no prédio.",
"Uma rede predial de gás pode dispensar o cobre com dois sistemas: Sigas Termofusão, de aço e polietileno, nas prumadas e ramais principais, e Sigas Flex, multicamada, no trecho até o ponto de consumo. A instalação segue a ABNT NBR 15526.",
f'''<h2>Os dois sistemas</h2>
{spec(["", "Sigas Termofusão", "Sigas Flex"], [
    ["Composição", "Alma de aço (mín. 0,8 mm) e capa de polietileno (mín. 2,3 mm)", "PE-X / alumínio / PE-X"],
    ["União", "Termofusão", "Conexão de latão prensada"],
    ["Diâmetros", "20 a 110 mm", "16 a 32 mm"],
    ["Norma do produto", "ABNT NBR 17247-1 e 2", "ABNT NBR 16821 e ISO 17484"],
    ["Uso", "Prumada e ramal principal", "Ramal até o ponto de consumo"],
])}
<figure class="figure-wide"><img src="assets/img/te-gas-flex.webp" width="1280" height="960" alt="Tê de Sigas Termofusão em prumada preta, com duas saídas prensadas para o tubo Sigas Flex" loading="lazy" decoding="async"><figcaption>Transição na obra: a prumada termofundida sai por um tê e passa para o Flex nas duas pontas.</figcaption></figure>
<h2>O que muda em relação ao cobre</h2>
<ul><li>A rede dispensa solda e selante.</li><li>O polietileno protege o aço contra corrosão.</li><li>O tubo não tem valor de sucata, o que tira o motivo do furto no canteiro.</li></ul>
<h2>Cuidados</h2>
<ul><li>A linha amarela exposta ao sol precisa de fita aluminizada. A linha negra já tem proteção UV.</li><li>O instalador precisa de treinamento e das ferramentas do sistema.</li><li>Confirme as exigências da concessionária e do Corpo de Bombeiros do local da obra.</li></ul>''', ["gas", "guia-ar-condicionado-multicamada", "engenharia"]),

"guia-ar-condicionado-multicamada": ("Ar-condicionado em multicamada, sem cobre | MYB Hidráulica", "Tubo multicamada para linha frigorígena de split, multi split e VRF: fluidos, pressão, temperatura e o que confirmar com o fabricante.",
"O Sigas Air Tec é um tubo multicamada para linha frigorígena de split, multi split e VRF. Atende R410A, R32, R22, R134A e R407A, com até 45 bar e de −40 a 95 °C. A compatibilidade final deve ser confirmada com o fabricante do equipamento.",
f'''<h2>Dados do tubo</h2>
{spec(["Característica", "Sigas Air Tec"], [
    ["Composição", "PE-RT / alumínio / PE-RT, preto"], ["Diâmetros", "14 a 20 mm"], ["Pressão", "40 bar de trabalho, 45 bar no máximo"], ["Temperatura", "−40 a 95 °C"], ["Norma", "ASTM F3346-19"],
])}
<h2>Por que decidir no projeto</h2>
<p>A infraestrutura de ar-condicionado costuma ser definida no fim da obra. Quando entra no projeto junto com água e gás, o trajeto, o shaft e os pontos de espera são compatibilizados, e o material sai no mesmo levantamento.</p>
<h2>O que confirmar antes de especificar</h2>
<ul><li>Fluido e pressão do equipamento escolhido.</li><li>Diâmetros pedidos pelo fabricante para líquido e gás.</li><li>Comprimento e desnível máximos da linha.</li><li>Efeito sobre a garantia do equipamento.</li></ul>''', ["ar-condicionado", "guia-gas-sem-cobre", "engenharia"]),

"guia-kit-hidraulico": ("Kit hidráulico ou montagem no andar? | MYB Hidráulica", "O que muda no cronograma, na equipe e no custo quando a hidráulica chega em kits, e como comparar com a montagem convencional.",
"Com kit, medir, cortar, unir e testar passam para a fábrica. No andar, o instalador fixa o conjunto e liga os pontos. O kit pode custar mais que o material solto, por isso a comparação precisa incluir mão de obra, perda, retrabalho e prazo.",
f'''<h2>Quem faz o quê</h2>
{spec(["Etapa", "Montagem no andar", "Com kit"], [
    ["Medir e cortar", "Unidade por unidade", "Na fábrica, por tipologia"], ["Unir tubo e conexão", "No andar", "Na bancada"], ["Primeiro teste", "Depois de montado na parede", "Antes de sair da fábrica"], ["No andar tipo", "Montagem completa", "Fixar, ligar e testar o conjunto"],
])}
<h2>Como comparar o custo</h2>
<ol><li>Some o material solto da tipologia, com a perda prevista.</li><li>Acrescente as horas de instalador por unidade.</li><li>Inclua o que a estrutura do kit elimina, como alvenaria e montantes no caso do Steel Wall.</li><li>Compare o total por unidade, não o preço do kit isolado.</li></ol>
<h2>Um exemplo com números</h2>
<p>Num estudo da MYB com 450 unidades, os kits do <a href="steel-wall.html">Steel Wall</a> custaram R$ 43.425 a mais. O total do shaft ficou R$ 92.469 mais barato, porque a alvenaria foi eliminada. O resultado varia conforme o projeto.</p>
<h2>O que o kit exige da obra</h2>
<ul><li>Projeto definido antes da produção, porque a cota vira medida de fábrica.</li><li>Aprovação da prancha de cada tipologia.</li><li>Espaço e ordem para receber a carga por pavimento.</li></ul>''', ["kits-hidraulicos", "steel-wall", "industrializacao"]),

"guia-shaft-visitavel": ("Shaft visitável: manutenção sem quebra | MYB Hidráulica", "Como projetar um shaft hidráulico visitável: tampas de inspeção, painéis e módulos removíveis para manutenção sem quebrar parede.",
"Shaft visitável é o que permite chegar a registros e prumadas sem demolir a parede. O acesso pode ser por tampa de inspeção, painel ou módulo removível, e precisa ser definido no projeto.",
f'''<h2>Formas de acesso</h2>
{spec(["Solução", "Acesso", "Quando usar"], [
    ['<a href="tampa-de-shaft.html">Tampa de inspeção</a>', "A um ponto. Fechada ou ventilada, de 300 × 200 ou 500 × 300 mm", "Registro ou conexão que precisa de acesso localizado"],
    ["Parede hidráulica", "Definido no projeto, conforme as chapas", "Área de serviço com aquecedor, tanque e medidor"],
    ["Steel Wall", "Ao shaft inteiro, retirando o módulo", "Shaft que concentra prumadas e registros"],
])}
<h2>O que decidir no projeto</h2>
<ul><li>Quais registros e conexões precisam de acesso.</li><li>De que lado a manutenção vai trabalhar.</li><li>Que acabamento fica na frente e como ele é removido.</li><li>Se o shaft recebe gás, qual ventilação a norma e a concessionária exigem.</li></ul>
<h2>Na prática</h2>
<p>No <a href="steel-wall.html">Steel Wall</a>, o módulo é separado, retirado e recolocado. Num shaft fechado em alvenaria, o mesmo serviço começa com a quebra da parede e termina com a reforma do acabamento.</p>''', ["steel-wall", "parede-hidraulica", "engenharia"]),
    }


NOMES = {"kits-hidraulicos": "Kits hidráulicos", "parede-hidraulica": "Parede hidráulica", "steel-wall": "Steel Wall"}


def build_central():
    hero = page_hero(None, [("index.html", "Início"), (None, "Central técnica")], "Central técnica",
        "Guias da engenharia da MYB sobre tubulação em termoplásticos, normas e industrialização de instalações prediais.",
        "Tem outra dúvida?", f'<p>Pergunte pelo <a href="{wa("Olá! Tenho uma dúvida técnica:")}" target="_blank" rel="noopener">WhatsApp</a>. As perguntas que mais aparecem viram guia.</p>')
    body = f'''{hero}
<section class="section"><div class="wrap"><ul class="guides guides-pagina">{guide_links(h="h2")}</ul></div></section>
<section class="section-tight bg-aco"><div class="wrap"><h2>Catálogos</h2><p>Catálogo técnico do Steel Wall e catálogo geral da MYB em PDF.</p><p><a class="btn btn-navy" href="materiais.html">Baixar catálogos</a></p></div></section>'''
    page("central-tecnica", "Central técnica de instalações prediais | MYB Hidráulica",
         "Guias sobre PPR, PEX, PERT, termofusão, Sigas, ar-condicionado sem cobre, kits hidráulicos e shaft visitável, para quem projeta e executa.", body)
    nomes = {**NOMES, **{s[0]: s[1] for s in SEGMENTS}, **{g[0]: g[1] for g in GUIDES}}
    for g in GUIDES:
        titulo, desc, curta, corpo, rel = guias()[g[0]]
        hero = page_hero(g[2], [("index.html", "Início"), ("central-tecnica.html", "Central técnica"), (None, g[3])], e(g[1]), e(curta),
            "Engenharia MYB", f'<p>Atualizado em <time datetime="{HOJE}">27 de dezembro de 2026</time>.</p>')
        links = "".join(f'<li><a href="{r}.html">{e(nomes[r])}</a></li>' for r in rel)
        body = f'''{hero}
<section class="section-tight"><div class="wrap content-grid">
  <article class="prose" style="--c:var({g[2]})">{corpo}</article>
  <div>{sticky("Dúvida no seu projeto?", "Projetista ou engenheiro de obra: a engenharia da MYB ajuda a escolher o sistema de cada trecho.", "Enviar projeto")}
    <nav aria-label="Relacionados" style="margin-top:1.5rem"><h3 style="font-size:1rem">Veja também</h3><ul class="toc">{links}</ul></nav></div>
</div></section>'''
        page(g[0], titulo, desc, body, [{"@type": "TechArticle", "headline": g[1], "description": desc, "inLanguage": "pt-BR", "datePublished": HOJE, "dateModified": HOJE,
            "mainEntityOfPage": f"{SITE}/{g[0]}.html", "author": {"@id": SITE + "/#empresa"}, "publisher": {"@id": SITE + "/#empresa"}}])


# ================================================================ CASOS
def build_casos():
    hero = page_hero(None, [("index.html", "Início"), (None, "Casos")], "Obras e casos",
        "Obras de construtoras atendidas pela MYB, de kits industrializados ao fornecimento completo de água e gás.",
        "Quer um caso parecido com a sua obra?", '<p>A engenharia mostra números de projetos com tipologia semelhante na reunião técnica.</p>')
    obras = "".join(f'<li><img src="assets/img/obra-{s}.webp" width="720" height="960" alt="Perspectiva: {v}, {e(n)}" loading="lazy" decoding="async"><h3>{e(n)}</h3><p>{e(c)}</p></li>' for s, n, c, v in OBRAS)
    body = f'''{hero}
<section class="section">
  <div class="wrap">
    <h2>Obras atendidas</h2>
    <ul class="obras">{obras}<li class="tambem"><h3>Também atendidas</h3><p>Jardins da Flórida (Máximo Aldana) e Park Meraki (Iben).</p><p><a href="contato.html">Enviar o projeto da sua obra</a></p></li></ul>
    <p class="small">Perspectivas ilustradas. Imagens: divulgação das construtoras e incorporadoras de cada empreendimento.</p>
  </div>
</section>
<section class="section bg-aco">
  <div class="wrap estudo">
    <figure>{img("steel-wall-obra", "Steel Wall instalado no shaft da obra", "(max-width: 900px) 100vw, 30vw")}</figure>
    <div>
      <h2>Estudo de custo do shaft com 450 unidades</h2>
      <p class="lead">Trocar a alvenaria do shaft pelo Steel Wall reduziu o custo previsto em cerca de 17%. São 359 unidades com kit de chuveiro e de área de serviço e 91 com aquecedor.</p>
      <p class="small">O resultado varia conforme o projeto.</p>
      <p><a class="btn btn-navy" href="steel-wall.html#comparativo">Ver a conta item a item</a></p>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head"><h2>Entregas recentes</h2><p>Registros da fábrica e das entregas. Cada lote sai identificado por tipologia, pavimento e unidade.</p></div>
    <div class="mosaic">
      <figure class="m1">{img("kits-ppr-2", "Lote de kits de PPR prontos no galpão", "(max-width: 900px) 100vw, 42vw")}<figcaption>Lote de kits de PPR para residencial vertical.</figcaption></figure>
      <figure class="m2">{img("carga-kits", "Caminhão carregado com kits de água quente", "(max-width: 900px) 100vw, 33vw")}<figcaption>Carga de kits com tubulação de água quente.</figcaption></figure>
      <figure class="m3">{img("kits-pex", "Kits com tubos vermelhos estocados", "(max-width: 900px) 50vw, 25vw")}<figcaption>Kits em PERT aguardando expedição.</figcaption></figure>
      <figure class="m4">{img("parede-hidraulica-lateral", "Parede hidráulica inteira vista de lado, com as travessas identificadas", "(max-width: 900px) 50vw, 25vw")}<figcaption>Parede hidráulica com as travessas identificadas.</figcaption></figure>
      <figure class="m5">{img("carga-quadros", "Caminhão carregado com estruturas galvanizadas da MYB", "(max-width: 900px) 50vw, 33vw")}<figcaption>Estruturas galvanizadas prontas para a entrega.</figcaption></figure>
      <figure class="m6">{img("kit-obra-laser", "Kit instalado na obra e alinhado com laser", "(max-width: 900px) 100vw, 33vw")}<figcaption>Kit fixado e alinhado no andar tipo.</figcaption></figure>
    </div>
  </div>
</section>'''
    page("casos", "Projetos e casos | MYB Hidráulica",
         "Obras atendidas pela MYB com Cyrela, Vibra, Trisul, Helbor, Sinco e outras construtoras, e o estudo de custo do Steel Wall com 450 unidades.", body)


# ================================================================ MATERIAIS
def build_materiais():
    def size(p):
        return f"PDF, {os.path.getsize(os.path.join(ROOT, p)) / 1048576:.1f} MB".replace(".", ",")
    hero = page_hero(None, [("index.html", "Início"), (None, "Materiais")], "Catálogos e materiais técnicos",
        "Catálogos, fichas e materiais de apoio para especificação e orçamento.",
        "Ficha técnica de um item específico?", f'<p>Peça à engenharia pelo <a href="{wa("Olá! Preciso da ficha técnica de:")}" target="_blank" rel="noopener">WhatsApp</a> ou pelo e-mail {EMAIL}.</p>')
    body = f'''{hero}
<section class="section">
  <div class="wrap" style="max-width:900px;margin-inline:auto">
    <ul class="downloads">
      <li><span class="ico">PDF</span><div><h2>Catálogo técnico Steel Wall</h2><p>Shaft modular bipartido: características, vistas, sequência de manutenção. {size("assets/docs/catalogo-tecnico-steel-wall.pdf")}.</p></div><a class="btn btn-navy" href="assets/docs/catalogo-tecnico-steel-wall.pdf" download aria-label="Baixar catálogo técnico Steel Wall">{I["download"]} Baixar</a></li>
      <li><span class="ico">PDF</span><div><h2>Catálogo geral MYB</h2><p>TH Kits, TH Flex e TH Steel: kits, códigos e sistemas de tubulação. {size("assets/docs/catalogo-myb.pdf")}.</p></div><a class="btn btn-navy" href="assets/docs/catalogo-myb.pdf" download aria-label="Baixar catálogo geral MYB">{I["download"]} Baixar</a></li>
      <li><span class="ico">BIM</span><div><h2>Bibliotecas BIM dos sistemas</h2><p>As bibliotecas BIM das linhas Acqua System, Sigas e Duratop são disponibilizadas pelo fabricante. A engenharia indica a versão certa para o seu projeto.</p></div><a class="btn btn-line" href="{wa("Olá! Preciso das bibliotecas BIM para o meu projeto.")}" target="_blank" rel="noopener">Solicitar</a></li>
      <li><span class="ico">DWG</span><div><h2>Pranchas de kits por tipologia</h2><p>Feitas para cada obra a partir do projeto do cliente. Envie o projeto para receber as pranchas de aprovação.</p></div><a class="btn btn-line" href="contato.html">Enviar projeto</a></li>
    </ul>
    <h2 class="manuais-titulo">Manuais do fabricante</h2>
    <p>PDFs no site da Tecnofluidos, que mantém a versão mais recente.</p>
    <ul class="manuais">{manuais()}</ul>
  </div>
</section>'''
    page("materiais", "Catálogos e materiais técnicos | MYB Hidráulica",
         "Baixe os catálogos MYB e Steel Wall e abra os manuais de PPR, PERT, Sigas, Duratop e Demafix. Solicite BIM e pranchas de kits.", body)


# ================================================================ SOBRE
def build_sobre():
    hero = page_hero(None, [("index.html", "Início"), (None, "A MYB")], "Engenharia e fábrica para instalações prediais",
        "A MYB orienta, desenvolve e fornece soluções completas de instalações prediais para engenheiros, projetistas, construtoras e instaladoras.",
        "Onde estamos", "<p>Escritório no Butantã, em São Paulo, e fábrica em Cajamar (SP).</p>")
    body = f'''{hero}
<section class="section">
  <div class="wrap split">
    <div class="prose">
      <h2>O que a MYB faz</h2>
      <p>Recebemos o projeto hidráulico e de gás, fazemos o levantamento, propomos o que vale industrializar e fornecemos o resto do material. Kits e material solto saem no mesmo pedido.</p>
      <p>Somos <strong>fabricante de chapas metálicas</strong> (tampas, shafts e kits) <strong>e representante Tecnofluidos</strong>. O material de água, gás, esgoto e ar-condicionado vem de um só fornecedor.</p>
      <p>Nosso foco são sistemas de tubulação em termoplásticos de alto desempenho para água quente, água fria, gás e ar-condicionado, e a industrialização das instalações prediais.</p>
      <h2>Três marcas, uma operação</h2>
      <ul>
        <li><strong>TH Kits:</strong> kits hidráulicos industrializados, sob projeto.</li>
        <li><strong>TH Flex:</strong> sistemas de tubulação das <a href="linhas-tecnofluidos.html">linhas Tecnofluidos</a>: Acqua System, Sigas, Duratop, Demafix e Polytherm.</li>
        <li><strong>TH Steel:</strong> estruturas e chapas metálicas da fábrica própria, incluindo o Steel Wall e as paredes hidráulicas.</li>
      </ul>
      <h2>A fábrica</h2>
      <p>Em Cajamar ficam a montagem dos kits e a fábrica de chapas. A capacidade é de até 20 mil kits por mês, e cada kit passa por teste de estanqueidade antes de sair.</p>
    </div>
    <figure>{img("fabrica-linha", "Vista do alto da linha de montagem de kits na fábrica de Cajamar", "(max-width: 900px) 100vw, 45vw")}<figcaption>Linha de montagem em Cajamar.</figcaption></figure>
  </div>
</section>
<section class="section bg-aco">
  <div class="wrap">
    <div class="section-head"><h2>Endereços e horário</h2><p>Visitas à fábrica com agendamento.</p></div>
    <div class="contact-cards" style="grid-template-columns:repeat(auto-fit,minmax(240px,1fr));display:grid;gap:0 2rem">
      <div><h3>Escritório comercial</h3><p>Av. Vital Brasil, 305, sala 805<br>Butantã, São Paulo, SP</p></div>
      <div><h3>Fábrica e estoque</h3><p>R. Alfredo Del Vigna, 198<br>Jordanésia, Cajamar, SP</p></div>
      <div><h3>Horário</h3><p>Segunda a quinta, 8h às 18h<br>Sexta, 8h às 17h</p></div>
      <div><h3>Contato</h3><p><a href="{wa()}" target="_blank" rel="noopener">WhatsApp {WA_FMT}</a><br><a href="tel:+551130310808">{TEL}</a><br><a href="mailto:{EMAIL}">{EMAIL}</a></p></div>
    </div>
  </div>
</section>'''
    page("sobre", "A MYB | Engenharia e industrialização de instalações prediais",
         "Conheça a MYB: engenharia, consultoria técnica e fábrica própria de kits e estruturas em Cajamar (SP).", body)


# ================================================================ CONTATO
def build_contato():
    hero = page_hero(None, [("index.html", "Início"), (None, "Contato")], "Fale com a engenharia",
        "Envie o projeto para levantamento e proposta, ou tire uma dúvida técnica. Respondemos em horário comercial.",
        "Mais rápido pelo WhatsApp", f'<p><a href="{wa()}" target="_blank" rel="noopener">{WA_FMT}</a>. Mande o projeto em PDF ou DWG direto na conversa.</p>')
    segs = "".join(f'<label><input type="checkbox" name="segmento" value="{e(s[1])}"> {e(s[1])}</label>' for s in SEGMENTS)
    body = f'''{hero}
<section class="section-tight">
  <div class="wrap content-grid">
    <form class="form" id="form-contato" novalidate>
      <fieldset class="field full">
        <legend>O que você precisa?</legend>
        <div class="choices">
          <label><input type="radio" name="tipo" value="Orçamento de projeto" checked> Orçamento de projeto</label>
          <label><input type="radio" name="tipo" value="Consultoria técnica"> Consultoria técnica</label>
          <label><input type="radio" name="tipo" value="Outro assunto"> Outro assunto</label>
        </div>
      </fieldset>
      <div class="field"><label for="f-nome">Nome</label><input id="f-nome" name="nome" autocomplete="name" required><span class="err" id="e-nome"></span></div>
      <div class="field"><label for="f-empresa">Empresa</label><input id="f-empresa" name="empresa" autocomplete="organization" required><span class="err" id="e-empresa"></span></div>
      <div class="field"><label for="f-cargo">Cargo ou função <span class="opc">(opcional)</span></label><select id="f-cargo" name="cargo"><option value="">Selecione</option><option>Engenharia de obra</option><option>Suprimentos ou compras</option><option>Coordenação de instalações</option><option>Projetista</option><option>Instaladora</option><option>Outro</option></select></div>
      <div class="field"><label for="f-tel">WhatsApp</label><input id="f-tel" name="telefone" type="tel" inputmode="tel" autocomplete="tel" placeholder="(11) 90000-0000" required><span class="err" id="e-tel"></span></div>
      <div class="field full"><label for="f-email">E-mail</label><input id="f-email" name="email" type="email" autocomplete="email" required><span class="err" id="e-email"></span></div>
      <fieldset class="field full"><legend>Sistemas <span class="opc">(opcional)</span></legend><div class="choices">{segs}</div></fieldset>
      <div class="field"><label for="f-cidade">Cidade da obra <span class="opc">(opcional)</span></label><input id="f-cidade" name="cidade" autocomplete="address-level2"></div>
      <div class="field"><label for="f-unid">Número de unidades <span class="opc">(opcional)</span></label><input id="f-unid" name="unidades" inputmode="numeric" placeholder="Ex.: 240"><span class="hint">Aproximado, somando as torres.</span></div>
      <div class="field full"><label for="f-msg">Conte sobre a obra ou a dúvida <span class="opc">(opcional)</span></label><textarea id="f-msg" name="mensagem" placeholder="Fase da obra, tipologias, prazo para o material no canteiro…"></textarea></div>
      <p class="small full" style="grid-column:1/-1;margin:0">O botão abre o WhatsApp com seus dados preenchidos. Anexe o PDF ou DWG na conversa. Se preferir, envie para {EMAIL}.</p>
      <div class="form-status" id="f-status" role="status" aria-live="polite"></div>
      <div class="full" style="grid-column:1/-1"><button class="btn btn-navy" type="submit">{I["wa"]} Enviar e anexar o projeto no WhatsApp</button></div>
    </form>
    <div class="contact-cards">
      <div><h2>WhatsApp da engenharia</h2><p><a href="{wa()}" target="_blank" rel="noopener">{WA_FMT}</a></p></div>
      <div><h2>Telefone</h2><p><a href="tel:+551130310808">{TEL}</a></p></div>
      <div><h2>E-mail</h2><p><a href="mailto:{EMAIL}">{EMAIL}</a></p></div>
      <div><h2>Escritório</h2><p>Av. Vital Brasil, 305, sala 805, Butantã, São Paulo, SP</p></div>
      <div><h2>Fábrica</h2><p>R. Alfredo Del Vigna, 198, Jordanésia, Cajamar, SP</p></div>
      <div><h2>Horário</h2><p>Seg. a qui. 8h às 18h, sex. 8h às 17h</p></div>
    </div>
  </div>
</section>'''
    page("contato", "Contato e envio de projeto | MYB Hidráulica",
         "Envie seu projeto hidráulico ou de gás para levantamento e proposta, ou fale com a engenharia da MYB pelo WhatsApp (11) 98820-0543.", body)


def build_misc():
    with open(os.path.join(ROOT, "assets/img/favicon.svg"), "w") as f:
        f.write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" rx="7" fill="#18293b"/><rect x="4" y="9" width="7" height="14" rx="2" fill="#2f6be0"/><rect x="12.5" y="9" width="7" height="14" rx="2" fill="#149ea8"/><rect x="21" y="9" width="7" height="14" rx="2" fill="#5e4fd6"/></svg>')
    pages = ["", "kits-hidraulicos.html", "parede-hidraulica.html", "steel-wall.html", "tampa-de-shaft.html", "carenagem-plastica.html", "produtos.html", "central-tecnica.html", "casos.html", "materiais.html", "sobre.html", "contato.html"] + [s[0] + ".html" for s in SEGMENTS] + [s + ".html" for s in LINHAS_SLUGS] + [g[0] + ".html" for g in GUIDES]
    with open(os.path.join(ROOT, "sitemap.xml"), "w") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f"<url><loc>{SITE}/{p}</loc><lastmod>{HOJE}</lastmod></url>" for p in pages) + "</urlset>\n")
    with open(os.path.join(ROOT, "robots.txt"), "w") as f:
        f.write(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")


if __name__ == "__main__":
    build_home(); build_kits(); build_parede(); build_segments(); build_steel_wall(); build_tampa(); build_carenagem(); build_produtos(); build_linhas(); build_certificacoes(); build_central(); build_casos(); build_materiais(); build_sobre(); build_contato(); build_misc()
    print("ok")
