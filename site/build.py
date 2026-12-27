#!/usr/bin/env python3
"""Gera o site estático da MYB Hidráulica (páginas HTML a partir de dados)."""
import html, json, os, urllib.parse

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = ROOT

SITE = "https://www.myb.ind.br"
WA_NUM = "5511988200543"
WA_FMT = "(11) 98820-0543"
TEL = "(11) 3031-0808"
EMAIL = "vendas@myb.ind.br"
IG = "https://www.instagram.com/myb.hidraulica/"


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

LOGO = (
    '<svg viewBox="0 0 112 34" role="img" aria-label="MYB">'
    '<rect x="0" y="0" width="34" height="34" rx="8" fill="#2f6be0"/>'
    '<rect x="39" y="0" width="34" height="34" rx="8" fill="#149ea8"/>'
    '<rect x="78" y="0" width="34" height="34" rx="8" fill="#5e4fd6"/>'
    '<g fill="#fff" font-family="Montserrat, Arial, sans-serif" font-weight="800" font-size="19" text-anchor="middle">'
    '<text x="17" y="24">M</text><text x="56" y="24">Y</text><text x="95" y="24">B</text></g></svg>'
)

SEGMENTS = [
    ("agua-quente", "Água quente", "--quente", "Do aquecedor ao ponto de consumo, com dilatação, isolamento e fixação resolvidos no projeto.", "PPR PN20 e PN25 · PE-RT tipo II · PPR com alma de alumínio"),
    ("agua-fria", "Água fria", "--fria", "Prumadas, barriletes, ramais e áreas molhadas com tubo, conexão e pressão de trabalho especificados.", "PPR PN12 e PN20 · PE-Xa · PE-RT tipo II"),
    ("gas", "Gás", "--gas", "Redes de gás natural e GLP em termoplástico com alma de aço, do medidor ao fogão.", "Sigas Termofusão · Sigas Flex"),
    ("ar-condicionado", "Ar-condicionado", "--ar", "Infraestrutura frigorígena em multicamada para split, multi split e VRF, sem cobre.", "Sigas Air Tec"),
    ("industrializacao", "Industrialização predial", "--ind", "Kits, paredes hidráulicas e estruturas fabricados em série por tipologia, testados antes de sair.", "TH Kits · TH Steel · Steel Wall"),
    ("engenharia", "Engenharia e soluções construtivas", "--eng", "Levantamento, compatibilização e desenvolvimento de soluções para cada projeto.", "Levantamento de quantitativos · Pranchas · Comparativos"),
]
SEGMAP = {s[0]: s for s in SEGMENTS}

NAV = [
    ("steel-wall.html", "Steel Wall"),
    ("produtos.html", "Produtos"),
    ("central-tecnica.html", "Central técnica"),
    ("casos.html", "Casos"),
    ("materiais.html", "Materiais"),
    ("sobre.html", "A MYB"),
]


def header(active):
    mega = "".join(
        f'<a href="{s[0]}.html"><i style="background:var({s[2]})"></i><div><strong>{e(s[1])}</strong><span>{e(s[4])}</span></div></a>'
        for s in SEGMENTS
    )
    seg_active = ' aria-current="page"' if active in SEGMAP else ""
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
        <button type="button" aria-expanded="false" aria-controls="mega"{seg_active}>Segmentos {I["chev"]}</button>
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
    segs = "".join(f'<li><a href="{s[0]}.html">{e(s[1])}</a></li>' for s in SEGMENTS)
    band = f'''<section class="cta-band on-dark" aria-labelledby="cta-h">
  <div class="wrap">
    <div>
      <h2 id="cta-h">Tem um projeto na mesa?</h2>
      <p>Mande o projeto hidráulico ou de gás em PDF ou DWG. A engenharia da MYB faz o levantamento, indica o que vale industrializar e devolve a proposta.</p>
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
        <p><a href="{IG}" target="_blank" rel="noopener" style="display:inline-flex;gap:.5rem;align-items:center"><span style="width:20px;height:20px;display:inline-block">{I["ig"]}</span>@myb.hidraulica</a></p>
      </div>
      <div><h3>Segmentos</h3><ul>{segs}</ul></div>
      <div><h3>MYB</h3><ul>
        <li><a href="steel-wall.html">Steel Wall</a></li>
        <li><a href="produtos.html">Produtos</a></li>
        <li><a href="central-tecnica.html">Central técnica</a></li>
        <li><a href="casos.html">Casos</a></li>
        <li><a href="materiais.html">Catálogos e materiais</a></li>
        <li><a href="sobre.html">A MYB</a></li>
      </ul></div>
      <div><h3>Contato</h3><ul>
        <li><a href="{wa()}" target="_blank" rel="noopener">WhatsApp {WA_FMT}</a></li>
        <li><a href="tel:+551130310808">Telefone {TEL}</a></li>
        <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
        <li>Escritório: Av. Vital Brasil, 305, sala 805, Butantã, São Paulo, SP</li>
        <li>Fábrica: R. Alfredo Del Vigna, 198, Jordanésia, Cajamar, SP</li>
        <li>Seg. a qui. 8h às 18h, sex. 8h às 17h</li>
      </ul></div>
    </div>
    <div class="foot-bottom"><span>© 2026 MYB Soluções Hidráulicas. Todos os direitos reservados.</span><span>TH Kits · TH Flex · TH Steel</span></div>
  </div>
</footer>
<a class="wa-float" href="{wa()}" target="_blank" rel="noopener" aria-label="Falar com a engenharia no WhatsApp">{I["wa"]}<span>Fale com a engenharia</span></a>'''


def page(slug, title, desc, body, schema=None):
    canonical = SITE + "/" + ("" if slug == "index" else slug + ".html")
    ld = ""
    if schema:
        ld = '<script type="application/ld+json">' + json.dumps(schema, ensure_ascii=False) + "</script>"
    doc = f'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="claude:search" content="Site institucional e técnico da MYB Hidráulica, empresa de engenharia e industrialização de instalações prediais. Páginas de segmentos (água quente, água fria, gás, ar-condicionado), Steel Wall, produtos, central técnica, casos, materiais e contato. Visual claro com azul-marinho e amarelo, fotos reais da fábrica.">
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{SITE}/assets/img/kits-ppr-1400.webp">
<meta property="og:locale" content="pt_BR">
<meta name="theme-color" content="#18293b">
<link rel="icon" href="assets/img/favicon.svg" type="image/svg+xml">
<link rel="preload" href="assets/fonts/montserrat-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/css/site.css">
<script>document.documentElement.classList.add("js")</script>
{ld}
</head>
<body>
{header(slug)}
<main id="conteudo">
{body}
</main>
{footer(slug != "contato")}
<script src="assets/js/site.js" defer></script>
{HOT if slug == "contato" else ""}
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


def pipeline(colors=None, labels=True):
    cols = colors or [("var(--quente)", "água quente"), ("var(--fria)", "água fria"), ("var(--gas)", "gás"), ("var(--ar)", "ar-condicionado")]
    paths = []
    xs = [0.18, 0.43, 0.68, 0.9]
    for i, (c, lbl) in enumerate(cols):
        y = 22 + i * 16
        x = xs[i % 4] * 1440
        d = f"M-10 {y} H{x - 18} Q{x} {y} {x} {y + 18} V140"
        ln = int(x + 140)
        paths.append(f'<path class="pipe pipe-draw" style="--len:{ln};stroke:{c}" d="{d}"/>')
        if labels:
            paths.append(f'<text class="lbl" x="{x + 14}" y="112">{e(lbl)}</text>')
    return f'<div class="pipeline" aria-hidden="true"><svg viewBox="0 0 1440 120" preserveAspectRatio="xMidYMid slice">{"".join(paths)}</svg></div>'


def page_hero(seg_c, crumbs, h1, lead, aside_title=None, aside_body=None):
    cr = " / ".join(f'<a href="{h}">{e(t)}</a>' if h else e(t) for h, t in crumbs)
    aside = f'<aside><strong>{e(aside_title)}</strong>{aside_body}</aside>' if aside_title else "<div></div>"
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
    return f'''<aside class="sticky-card">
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
    tr = "".join("<tr><th scope=\"row\">" + r[0] + "</th>" + "".join(f"<td>{c}</td>" for c in r[1:]) + "</tr>" for r in rows)
    return f'<div class="table-scroll"><table class="spec"><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>'


HOT = '<script type="module">const h=self.claude?.hot,$=i=>document.getElementById(i),v=e=>/checkbox|radio/.test(e.type)?e.checked:e.value,was={},t={},L=new Promise(r=>addEventListener(\'DOMContentLoaded\',r)).then(()=>document.querySelectorAll(\'input,textarea,select\').forEach(e=>{if(/^[cr]|-o/.test(e.type)||!/[^a-z](file|select-m.*|pass(wd|words?|code|phrase|port)?|pwd|[a-z]*(secret|token)|(api|private)[\\W_]*keys?|cc(n.*)?|(credit|debit)?card(n.*)?|cv[vc]|security[\\W_]*(code|num.*)|ssn|iban|pin(code)?|t?otp|(account|routing)[\\W_]*n(um(ber)?|o)|one-time)[^a-z]/i.test([\'\',e.type,e.id,e.name,e.autocomplete,e.ariaLabel,e.placeholder,e.labels?.[0]?.textContent,\'\'].join().replace(/[A-Z]+/g,c=>\' \'+c)))was[e.id]=v(e)}));let n=0;for(const x of[\'keydown\',\'pointerdown\'])addEventListener(x,e=>e.isTrusted&&(n=0),true);addEventListener(\'input\',e=>{t[e.target.id]=1;h?.snapshot(()=>({_:Object.keys(t).filter(i=>i in was&&$(i)).map(i=>[i,was[i],v($(i))]),n:n+1}))},true);h?.ready(async d=>{await L;if((n=d.n|0)<9)d._?.forEach(([i,a,b])=>{const e=$(i),c=e&&v(e);if(e&&was[i]===a&&c!==b)if(b===!!b)e.click();else if(e.value=b,e.value!==b)e.value=c;else for(const x of[\'input\',\'change\'])e.dispatchEvent(new Event(x,{bubbles:true}))})})</script>'

ORG = {
    "@context": "https://schema.org",
    "@type": "Organization",
    "name": "MYB Soluções Hidráulicas",
    "url": SITE,
    "email": EMAIL,
    "telephone": "+55-11-3031-0808",
    "sameAs": [IG],
    "address": {"@type": "PostalAddress", "streetAddress": "Av. Vital Brasil, 305, sala 805", "addressLocality": "São Paulo", "addressRegion": "SP", "addressCountry": "BR"},
}


BUILDERS = ["Cyrela", "Vibra", "Sinco", "Rocontec", "Trisul", "Máximo Aldana", "Helbor", "Mundo Apto", "Bild", "Unitá", "Moura Dubeux", "Vitacon"]
OBRAS = [
    ("Eden", "Cyrela"), ("Infinity", "Sinco"), ("The Collection Vila Clementino", "Trisul"),
    ("Helbor Patteo Club São Bernardo", "Helbor"), ("Jardins da Flórida", "Máximo Aldana"), ("Senses", "Cyrela"),
    ("Park Meraki", "Iben"), ("Chanes", "Sinco"), ("Rio Tupã", "Vibra"), ("Quartier", "Rocontec"),
    ("Casa Ibirapuera", "Cyrela"), ("Vivaz Connection Klabin", "Cyrela"), ("Mundo Apto Ipiranga", "Mundo Apto"), ("Seven Living", "Máximo Aldana"),
]

# ================================================================ HOME
def build_home():
    seg_rows = "".join(
        f'''<li><a href="{s[0]}.html" style="--c:var({s[2]})"><span class="bar"></span><h3>{e(s[1])}</h3><p>{e(s[3])}</p><span class="sys">{e(s[4])}</span>{I["arrow"].replace('<svg ', '<svg class="go" ')}</a></li>'''
        for s in SEGMENTS
    )
    reels = [
        ("reel-1", "Teste de estanqueidade: nenhum kit sai sem ele"),
        ("reel-2", "Sigas: a obra sem cobre na rede de gás"),
        ("reel-3", "Steel Wall: o shaft que chega em 2 partes"),
        ("reel-4", "PPR termofusão: duas peças viram uma"),
        ("reel-5", "Kit de chuveiro com aquecedor"),
        ("reel-6", "Conexão PERT por anel deslizante"),
    ]
    reel_html = "".join(f'<a href="{IG}" target="_blank" rel="noopener"><img src="assets/img/{r}.webp" alt="{e(t)}" loading="lazy" width="432" height="768"></a>' for r, t in reels)
    body = f'''
<section class="hero">
  <div class="wrap">
    <div>
      <h1>Engenharia de instalações prediais em <em>termoplásticos de alto desempenho</em>.</h1>
      <p class="lead">A MYB especifica, industrializa e fornece sistemas de água quente, água fria, gás e ar-condicionado para construtoras, projetistas e instaladoras. Começamos pelo projeto, não pelo produto.</p>
      <div class="hero-actions">
        <a class="btn btn-navy" href="contato.html">{I["upload"]} Enviar projeto para análise</a>
        <a class="btn btn-line" href="{wa()}" target="_blank" rel="noopener">{I["wa"]} Falar com a engenharia</a>
      </div>
      <ul class="hero-proof">
        <li>{I["check"]} Fábrica própria em Cajamar (SP)</li>
        <li>{I["check"]} Capacidade de até 20 mil kits por mês</li>
        <li>{I["check"]} Kits testados antes de sair</li>
      </ul>
    </div>
    <figure class="hero-figure">
      {img("fabrica-linha", "Linha de montagem da fábrica da MYB em Cajamar, com kits hidráulicos em produção", "(max-width: 900px) 100vw, 40vw", eager=True)}
      <figcaption><strong>Fábrica MYB, Cajamar.</strong> Kits montados por tipologia, identificados por pavimento e unidade.</figcaption>
    </figure>
  </div>
</section>
{pipeline()}
<section class="section" aria-labelledby="seg-h">
  <div class="wrap">
    <div class="section-head">
      <h2 id="seg-h">Seis frentes, uma engenharia.</h2>
      <p>Cada sistema tem aplicação, especificação e norma próprias. Escolha o segmento para ver como a MYB trabalha nele.</p>
    </div>
    <ul class="segments">{seg_rows}</ul>
  </div>
</section>

<section class="section bg-white" aria-labelledby="proc-h">
  <div class="wrap">
    <div class="section-head">
      <h2 id="proc-h">Antes do produto, a engenharia.</h2>
      <p>O projeto chega, a engenharia lê, e só então se decide o que vira kit e o que vai como material. É assim que a obra ganha prazo sem perder controle.</p>
    </div>
    <ol class="process">
      <li><span class="n">1</span><h3>Projeto</h3><p>Você envia o projeto hidráulico ou de gás em PDF ou DWG, com as tipologias e o número de unidades.</p></li>
      <li><span class="n">2</span><h3>Levantamento</h3><p>A engenharia faz o levantamento de quantitativos, compatibiliza os pontos e propõe o que vale industrializar.</p></li>
      <li><span class="n">3</span><h3>Aprovação e fábrica</h3><p>Cada tipologia vira uma prancha para aprovação. Aprovada, entra em produção em série e passa por teste de estanqueidade.</p></li>
      <li><span class="n">4</span><h3>Entrega na obra</h3><p>Kits identificados por pavimento e unidade, mais o restante do material de água e gás, num fornecedor só.</p></li>
    </ol>
  </div>
</section>

<section class="section on-dark" aria-labelledby="sw-h">
  <div class="wrap split">
    <figure>
      {img("steel-wall-obra", "Steel Wall instalado no shaft de uma obra, com registros, prumadas e tubo de gás fixados na estrutura galvanizada", "(max-width: 900px) 100vw, 45vw", ratio="490/760")}
      <figcaption>Steel Wall na obra: a estrutura galvanizada já é a parede do shaft.</figcaption>
    </figure>
    <div>
      <h2 id="sw-h">Steel Wall: o shaft que dispensa a alvenaria.</h2>
      <p class="lead">Estrutura bipartida em aço galvanizado, do piso ao teto, que sustenta os kits e recebe a placa de drywall diretamente. Saem da obra os montantes, a fiada de blocos, a vedação e o acabamento de alvenaria.</p>
      <table class="compare">
        <caption>Estudo real de uma obra com 450 unidades</caption>
        <thead><tr><th scope="col">Item</th><th scope="col" class="r">Alvenaria + drywall</th><th scope="col" class="r">Steel Wall</th></tr></thead>
        <tbody>
          <tr><th scope="row">Kits hidráulicos</th><td class="r">R$ 182.364</td><td class="r">R$ 225.789</td></tr>
          <tr><th scope="row">Alvenaria do shaft</th><td class="r">R$ 269.994</td><td class="r gain">eliminada</td></tr>
          <tr><th scope="row">Drywall</th><td class="r">R$ 92.933</td><td class="r">R$ 227.033</td></tr>
        </tbody>
        <tfoot><tr><th scope="row">Total</th><td class="r">R$ 545.291</td><td class="r">R$ 452.822</td></tr></tfoot>
      </table>
      <p class="saving"><strong class="num">R$ 92.469</strong><span>a menos na obra, cerca de 17%.</span></p>
      <p class="small">O kit com estrutura custa mais por unidade; a economia vem da alvenaria que deixa de existir. O resultado varia conforme o projeto.</p>
      <p style="margin-top:1.5rem"><a class="btn btn-signal" href="steel-wall.html">Conhecer o Steel Wall {I["arrow"]}</a></p>
    </div>
  </div>
</section>


<section class="section-tight bg-paper2" aria-labelledby="cl-h">
  <div class="wrap">
    <div class="section-head" style="margin-bottom:1.6rem">
      <h2 id="cl-h" style="font-size:var(--step-3)">Mais de 220 obras fechadas com as construtoras de São Paulo.</h2>
      <p>Algumas das construtoras atendidas pela MYB. <a href="casos.html">Ver obras e casos</a></p>
    </div>
    <ul class="clients">{"".join(f"<li>{e(b)}</li>" for b in BUILDERS)}</ul>
  </div>
</section>
<section class="section" aria-labelledby="fab-h">
  <div class="wrap">
    <div class="section-head">
      <h2 id="fab-h">Do galpão para o canteiro.</h2>
      <p>O que se vê nas fotos é o que chega à obra: kits montados por tipologia, estruturas galvanizadas e carga organizada por pavimento.</p>
    </div>
    <div class="mosaic">
      <figure class="m1">{img("kits-ppr", "Centenas de kits de PPR verdes montados e enfileirados no galpão da MYB", "(max-width: 900px) 100vw, 42vw")}<figcaption>Kits de PPR prontos, um lote por tipologia.</figcaption></figure>
      <figure class="m2">{img("carga-quadros", "Quadros galvanizados carregados no caminhão para entrega", "(max-width: 900px) 100vw, 33vw")}<figcaption>Estruturas TH Steel a caminho da obra.</figcaption></figure>
      <figure class="m3">{img("kit-obra-laser", "Kit hidráulico instalado na obra e alinhado com nível a laser", "(max-width: 900px) 50vw, 25vw")}<figcaption>Kit instalado e alinhado no laser.</figcaption></figure>
      <figure class="m4">{img("kits-registros", "Kits com registros estocados no galpão", "(max-width: 900px) 50vw, 25vw")}<figcaption>Registros montados e testados.</figcaption></figure>
      <figure class="m5">{img("carga-kits", "Kits com tubos vermelhos de água quente carregados no caminhão", "(max-width: 900px) 100vw, 33vw")}<figcaption>Carga separada por pavimento.</figcaption></figure>
    </div>
  </div>
</section>

<section class="section bg-white" aria-labelledby="ct-h">
  <div class="wrap">
    <div class="section-head">
      <h2 id="ct-h">Central técnica.</h2>
      <p>Respostas diretas para as dúvidas que mais aparecem em obra e em projeto. Sem jargão de catálogo.</p>
    </div>
    <ul class="guides">
      {guide_links(limit=4)}
    </ul>
    <p style="margin-top:2rem"><a class="btn btn-line" href="central-tecnica.html">Ver todos os guias {I["arrow"]}</a></p>
  </div>
</section>

<section class="section" aria-labelledby="ig-h">
  <div class="wrap">
    <div class="section-head">
      <h2 id="ig-h">A fábrica e a obra, toda semana no Instagram.</h2>
      <p>Bastidores, testes, comparativos e explicações técnicas em vídeos curtos. <a href="{IG}" target="_blank" rel="noopener">Seguir @myb.hidraulica</a></p>
    </div>
    <div class="reels">{reel_html}</div>
  </div>
</section>
'''
    page("index", "MYB Hidráulica | Engenharia de instalações prediais em termoplásticos",
         "Engenharia, consultoria técnica e industrialização de instalações prediais: água quente, água fria, gás e ar-condicionado em termoplásticos de alto desempenho. Fábrica em Cajamar (SP).",
         body, ORG)


GUIDES = [
    ("ppr-pert", "PPR, PE-Xa ou PE-RT: qual tubo em cada trecho", "--quente", "Água quente e fria",
     "Rígido por termofusão ou flexível por união mecânica? Depende do trecho, da temperatura e de quem vai instalar."),
    ("termofusao", "Termofusão: como duas peças viram uma", "--fria", "Água quente e fria",
     "O que acontece a 260 °C, por que a junta não tem rosca nem cola e onde ficam os cuidados."),
    ("sigas-cobre", "Gás sem cobre: Sigas na prumada e no ramal", "--gas", "Gás",
     "Alma de aço, capa de polietileno e normas de instalação. E por que ninguém furta tubo de gás em termoplástico."),
    ("ar-sem-cobre", "Linha frigorígena de ar-condicionado em multicamada", "--ar", "Ar-condicionado",
     "Onde o tubo multicamada substitui o cobre na infraestrutura de split, multi split e VRF."),
    ("kit-cronograma", "Kit industrializado: o que muda no cronograma", "--ind", "Industrialização",
     "Montagem fora do canteiro, teste antes da entrega e menos gente no andar tipo."),
    ("shaft-visitavel", "Shaft visitável e manutenção sem quebra", "--eng", "Engenharia",
     "Por que pensar a manutenção no projeto barateia a obra e a vida útil do prédio."),
]


def guide_links(limit=None):
    out = []
    for g in GUIDES[:limit]:
        out.append(f'<li><a href="central-tecnica.html#{g[0]}"><span class="tag" style="--c:var({g[2]})"><i></i>{e(g[3])}</span><h3>{e(g[1])}</h3><p>{e(g[4])}</p></a></li>')
    return "".join(out)


# ================================================================ SEGMENTS
SEG_CONTENT = {
"agua-quente": dict(
    title="Água quente",
    lead="Sistemas para água quente em edifícios residenciais e comerciais, do aquecedor ao ponto de consumo, com tubo, conexão, isolamento e fixação especificados para a temperatura e a pressão de trabalho.",
    aside=("Sistemas que especificamos", "<p>PPR Acqua System PN20 e PN25 · PE-RT tipo II Acqua System Flex · PPR com alma de alumínio (Acqua Lúminum)</p>"),
    photo=("kit-chuveiro-ppr", "Kit de chuveiro em PPR com misturador, montado na estrutura metálica"),
    body=lambda: f'''
<h2>Qual sistema em cada trecho</h2>
<p>Na água quente, o que decide o sistema é a combinação de temperatura, pressão, traçado e forma de instalação. Em prédios, o mais comum é PPR nas prumadas e nos kits rígidos, e PE-RT nos ramais que correm por dentro do drywall.</p>
{spec(["Sistema", "União", "Diâmetros", "Onde rende mais"], [
    ["PPR PN20 / PN25", "Termofusão a 260 °C, sem rosca, solda ou cola", "20 a 160 mm", "Prumadas, barriletes, kits rígidos de chuveiro e aquecedor"],
    ["PE-RT tipo II", "Mecânica: anel deslizante ou crimpagem", "16 a 32 mm", "Ramais ponto a ponto em drywall, ligação ao misturador"],
    ["PPR com alma de alumínio", "Termofusão, após raspar a camada externa", "Linha Acqua Lúminum", "Trechos aparentes e calefação, onde a dilatação precisa ser menor"],
])}
<h2>O que resolver no projeto</h2>
<ul>
  <li><strong>Dilatação térmica.</strong> Tubo de água quente trabalha. Pontos fixos e deslizantes precisam estar definidos no projeto e na fixação.</li>
  <li><strong>Isolamento.</strong> Tubulação isolada perde menos calor no caminho e evita condensação. A MYB entrega o trecho já isolado de fábrica quando o projeto pede.</li>
  <li><strong>Raios UV.</strong> PPR e PE-RT não devem ficar expostos ao sol sem proteção.</li>
  <li><strong>Transição para metal.</strong> Registros, misturadores e aquecedores se ligam por peças de transição rosca-fusão, nunca por rosca aberta no tubo.</li>
  <li><strong>Ponto e fixação do aquecedor.</strong> Na parede hidráulica, as chapas de fixação do aquecedor e do tanque saem da fábrica posicionadas e identificadas.</li>
</ul>
<h2>Como a MYB entra</h2>
<p>Kits de chuveiro com registro ou misturador, em PPR ou PE-RT, para chuveiro elétrico ou com aquecedor; paredes hidráulicas com ponto do aquecedor; e o restante do material da obra no mesmo pedido. Os tubos e conexões são das linhas Acqua System, da Tecnofluidos, com garantia do fabricante.</p>
<h2>Dúvidas frequentes</h2>
{faq([
    ("PPR ou PE-RT na água quente?", "Os dois servem. O PPR é rígido e forma uma peça só na termofusão, o que favorece prumadas e kits. O PE-RT é flexível, usa menos conexões e corre melhor dentro do drywall. Muitas obras usam os dois, cada um no seu trecho."),
    ("Preciso isolar a tubulação de água quente?", "Em trechos longos ou que passam por áreas frias, sim: o isolamento reduz a perda de calor e a espera pela água quente no ponto. O projeto define onde."),
    ("Posso ligar o PPR direto num registro metálico?", "Não por rosca no tubo. A ligação é feita com conexão de transição, que tem inserto metálico de um lado e termofusão do outro."),
    ("Dá para usar PE-RT com aquecedor a gás?", "Sim, dentro dos limites de pressão e temperatura do fabricante: 10 bar na água fria e 6 bar a 70 °C para o PE-RT tipo II."),
])}'''),

"agua-fria": dict(
    title="Água fria",
    lead="Prumadas, barriletes, ramais e áreas molhadas com tubo, conexão e pressão de trabalho especificados, dimensionados conforme a ABNT NBR 5626.",
    aside=("Sistemas que especificamos", "<p>PPR Acqua System PN12 e PN20 · PE-Xa (ABNT NBR 15939) · PE-RT tipo II (ISO 22391)</p>"),
    photo=("kits-registros", "Kits de água fria com registros montados no galpão da MYB"),
    body=lambda: f'''
<h2>Qual sistema em cada trecho</h2>
<p>Água fria parece simples, mas é onde está o maior volume de material da obra. Escolher bem o sistema em cada trecho reduz conexões, tempo de instalação e pontos de vazamento.</p>
{spec(["Sistema", "Pressão / classe", "Diâmetros", "Onde rende mais"], [
    ["PPR PN12", "Somente água fria (linhas azuis no tubo)", "20 a 160 mm", "Prumadas e barriletes de água fria"],
    ["PPR PN20", "Água fria e quente", "20 a 160 mm", "Kits, cavaletes e trechos que dividem o shaft com a água quente"],
    ["PE-Xa", "ABNT NBR 15939", "16 a 32 mm", "Ramais flexíveis, distribuição por manifold"],
    ["PE-RT tipo II", "10 bar na água fria · ISO 22391", "16 a 32 mm", "Ramais ponto a ponto, área de serviço, cozinha"],
])}
<div class="note"><strong>Ligação entre sistemas.</strong> PE-RT e PE-Xa se ligam ao PPR por adaptador de transição, não por termofusão direta.</div>
<h2>O que resolver no projeto</h2>
<ul>
  <li><strong>Pontos por tipologia.</strong> Lavatório, vaso, ducha higiênica, pia, máquina de lavar e tanque: cada ponto com altura e afastamento definidos vira cota de fábrica.</li>
  <li><strong>Registros e medição.</strong> Registro geral, de gaveta e de pressão, e cavaletes de medição individualizada no shaft.</li>
  <li><strong>Fixação.</strong> Prumadas fixadas com suportes de engenharia (Demafix), com pontos fixos e deslizantes.</li>
  <li><strong>Raio de curvatura.</strong> Nos tubos flexíveis, respeitar o raio mínimo: 5 vezes o diâmetro no PE-RT e 6 vezes no PE-Xa.</li>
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
    aside=("Sistemas que especificamos", "<p>Sigas Termofusão (ABNT NBR 17247-1 e 2) · Sigas Flex multicamada (ABNT NBR 16821 e ISO 17484) · instalação conforme ABNT NBR 15526</p>"),
    photo=("carga-quadros", "Estruturas galvanizadas da MYB carregadas para entrega"),
    body=lambda: f'''
<h2>Os dois sistemas e onde cada um entra</h2>
{spec(["Sistema", "Construção", "Diâmetros e pressão", "Onde rende mais"], [
    ["Sigas Termofusão", "Tubo com alma de aço e capa de polietileno, unido por termofusão", "20 a 110 mm", "Prumadas, ramais principais e redes de distribuição de GN e GLP"],
    ["Sigas Flex", "Multicamada PE-X / alumínio / PE-X, conexão de latão prensada (perfil B)", "16 a 32 mm · 5 bar · −20 a 60 °C", "Ramal até o ponto de consumo; liga direto ao Sigas Termofusão, sem rosca"],
])}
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
    lead="Infraestrutura frigorígena em tubo multicamada para split, multi split e VRF. A tubulação deixa de ser de cobre e passa a ser especificada como o resto da instalação predial.",
    aside=("Sistema que especificamos", "<p>Sigas Air Tec: multicamada PE-RT / alumínio / PE-RT, norma ASTM F3346-19</p>"),
    photo=None,
    body=lambda: f'''
<h2>O sistema</h2>
{spec(["Característica", "Sigas Air Tec"], [
    ["Construção", "Multicamada PE-RT / alumínio / PE-RT, cor preta"],
    ["Fluidos refrigerantes", "R410A, R32, R22, R134A e R407A"],
    ["Diâmetros", "14 a 20 mm"],
    ["Pressão de trabalho", "45 bar"],
    ["Temperatura", "−40 a 95 °C"],
    ["Norma", "ASTM F3346-19"],
    ["Aplicações", "Split, multi split e VRF"],
])}
<h2>Por que levar o ar-condicionado para o projeto hidráulico</h2>
<p>Em empreendimentos residenciais, a infraestrutura de ar-condicionado costuma ficar para o fim, executada em cobre e com pouca padronização. Tratada como sistema de tubulação desde o projeto, ela pode ser levantada, especificada e fornecida junto com a água e o gás.</p>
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
    aside=("Na fábrica de Cajamar", "<p>Capacidade de até 20 mil kits por mês · TH Kits (kits) · TH Steel (estruturas e chapas) · teste de estanqueidade em cada kit</p>"),
    photo=("parede-hidraulica", "Parede hidráulica MYB: estrutura galvanizada do piso ao teto com tubulações e chapas identificadas"),
    body=lambda: f'''
<h2>Por que industrializar</h2>
<p>Um prédio repete a mesma tipologia dezenas ou centenas de vezes. Montar cada banheiro no canteiro é repetir o mesmo trabalho, com variação de qualidade a cada andar. Na fábrica, a tipologia vira um kit, e o kit sai igual do primeiro ao último.</p>
<ul>
  <li><strong>Obra padronizada:</strong> o mesmo kit, a mesma cota, em todas as unidades.</li>
  <li><strong>Menos retrabalho:</strong> cada kit passa por teste de estanqueidade antes da entrega.</li>
  <li><strong>Menos resíduo:</strong> corte e montagem acontecem na fábrica, não no andar.</li>
  <li><strong>Cronograma:</strong> no andar tipo, o instalador fixa e liga.</li>
</ul>
<h2>O que sai da fábrica</h2>
{spec(["Produto", "O que é", "Onde vai"], [
    ["Kit de chuveiro", "Registro ou misturador, tubos e conexões montados em quadro, em PPR ou PE-RT", "Banheiros, para chuveiro elétrico ou com aquecedor"],
    ["Kit área de serviço", "Pontos de tanque e máquina de lavar montados por tipologia", "Áreas de serviço"],
    ["Kit chicote", "Sub-ramais flexíveis prontos para os pontos de consumo", "Banheiro, cozinha, lavabo, varanda"],
    ["Parede hidráulica", "Estrutura galvanizada do piso ao teto com travessas e chapas identificadas: fixação e ponto do aquecedor, tanque, esgoto do tanque, suporte do medidor de gás", "Shafts e paredes técnicas"],
    ["Steel Wall", "Shaft modular bipartido que dispensa alvenaria e montantes", "Shafts hidráulicos"],
    ["Kit chassi para lavatório", "Estrutura galvanizada com registros de água fria e quente, fixada abaixo do lavatório", "Banheiros e lavabos"],
])}
<figure class="figure-wide">{img("kits-ppr-2", "Kits de PPR verdes empilhados no galpão, prontos para expedição", "(max-width: 1080px) 100vw, 800px")}<figcaption>Lote de kits de PPR por tipologia, pronto para expedição.</figcaption></figure>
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
    lead="Levantamento de quantitativos, compatibilização, pranchas para aprovação e desenvolvimento de soluções construtivas. É aqui que a proposta da MYB começa.",
    aside=("Para quem", "<p>Engenharia de obra, suprimentos e coordenação de instalações de construtoras · projetistas · instaladoras</p>"),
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
<figure class="figure-wide prancha"><img src="assets/img/prancha-kit.webp" alt="Prancha técnica de um kit de chuveiro com cotas da estrutura, posição do registro e vistas das cantoneiras" loading="lazy" width="1174" height="1009"><figcaption>Trecho de uma prancha de aprovação de kit de chuveiro: estrutura, cotas e posição de cada item.</figcaption></figure>
<h2>Soluções construtivas</h2>
<p>Quando o problema da obra não cabe num produto de catálogo, a engenharia desenvolve a solução. Foi assim que nasceu o <a href="steel-wall.html">Steel Wall</a>, o shaft modular bipartido com pedido de patente depositado no INPI, e as paredes hidráulicas com chapas específicas para cada obra.</p>
<h2>Consultoria para projetistas</h2>
<p>Para escritórios de projeto, a MYB apoia a escolha do sistema em cada trecho, a compatibilização com a industrialização e as normas aplicáveis: ABNT NBR 5626 para água fria e quente, ABNT NBR 15526 para instalação de gás, ABNT NBR 17247 e 16821 para os sistemas de gás em termoplástico.</p>
<h2>Dúvidas frequentes</h2>
{faq([
    ("O levantamento tem custo?", "O levantamento faz parte da proposta. Envie o projeto e a engenharia retorna com o que vale industrializar e o orçamento."),
    ("Em que formato envio o projeto?", "PDF ou DWG do projeto hidráulico e de gás, com a quantidade de unidades por tipologia."),
    ("Vocês atendem projetos fora de São Paulo?", "A fábrica fica em Cajamar (SP). Para obras em outros estados, fale com a engenharia para avaliar logística e prazo."),
])}'''),
}


def build_segments():
    for slug, s in SEG_CONTENT.items():
        seg = SEGMAP[slug]
        hero = page_hero(seg[2], [("index.html", "Início"), (None, "Segmentos"), (None, s["title"])], e(s["title"]) + ".", e(s["lead"]), s["aside"][0], s["aside"][1])
        photo = ""
        if s["photo"]:
            photo = f'<figure class="figure-wide" style="margin-top:0">{img(s["photo"][0], s["photo"][1], "(max-width: 1080px) 100vw, 800px", ratio="16/10")}</figure>'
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
      <nav aria-label="Outros segmentos" style="margin-top:1.5rem"><h3 style="font-size:1rem">Outros segmentos</h3><ul class="toc">{others}</ul></nav>
    </div>
  </div>
</section>'''
        page(slug, f"{s['title']} | MYB Hidráulica", s["lead"], body, ORG)


# ================================================================ STEEL WALL
def build_steel_wall():
    hero = page_hero("--eng", [("index.html", "Início"), ("produtos.html", "Produtos"), (None, "Steel Wall")],
        "Steel Wall: o shaft inteiro em estrutura metálica.",
        "Shaft modular bipartido em aço galvanizado, fabricado pela MYB, que vai do piso ao teto, sustenta os kits hidráulicos e elétricos e recebe a placa de drywall diretamente.",
        "Pedido de patente", "<p>Depositado no INPI. Desenvolvido e fabricado pela MYB na unidade de Cajamar (SP).</p>")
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
      <p>Montado o shaft, a equipe de drywall já faz o plaqueamento.</p>
      <figure class="figure-wide">{img("steel-wall-desenho", "Desenho técnico do Steel Wall em perspectiva, vista frontal desmontada e vista lateral montada, mostrando os dois módulos", "(max-width: 1080px) 100vw, 800px")}<figcaption>Os dois módulos independentes se encaixam na obra e formam um único shaft.</figcaption></figure>
      <h2>Como ele é</h2>
      <ul>
        <li><strong>Aço galvanizado,</strong> fabricado na fábrica de chapas da MYB (linha TH Steel).</li>
        <li><strong>Bipartido:</strong> dois módulos complementares, mais fáceis de transportar, manusear e instalar.</li>
        <li><strong>Sob projeto:</strong> dimensões, travessas, painéis e pontos de ancoragem definidos para cada obra.</li>
        <li><strong>Visitável:</strong> o módulo pode ser retirado e recolocado para manutenção, sem quebra.</li>
        <li><strong>Hidráulica e elétrica:</strong> sustenta, alinha e ancora kits e componentes dos dois sistemas.</li>
      </ul>
      <figure class="figure-wide">{img("steel-wall-kits", "Desenho do Steel Wall com tubulações de água quente e fria, registros e conexões ancorados na estrutura", "(max-width: 1080px) 100vw, 800px")}<figcaption>A mesma estrutura recebe e ancora tubos, registros e conexões.</figcaption></figure>
      <figure class="figure-wide">{img("steel-wall-retirada", "Sequência de fotos de um técnico retirando e recolocando um módulo do Steel Wall", "(max-width: 1080px) 100vw, 800px")}<figcaption>Módulo separado, reposicionado e recomposto: manutenção sem quebrar parede.</figcaption></figure>
      <h2>O comparativo de 450 unidades</h2>
      <p>Estudo feito para uma obra real com 450 unidades: 359 com kit de chuveiro e kit de área de serviço e 91 nas versões com aquecedor. Os valores comparam o modelo com alvenaria e drywall com o modelo Steel Wall.</p>
      <div class="table-scroll"><table class="compare">
        <thead><tr><th scope="col">Item</th><th scope="col" class="r">Alvenaria + drywall</th><th scope="col" class="r">Steel Wall</th></tr></thead>
        <tbody>
          <tr><th scope="row">Kits hidráulicos (industrialização)</th><td class="r">R$ 182.364</td><td class="r">R$ 225.789</td></tr>
          <tr><th scope="row">Alvenaria: mão de obra, 36.900 blocos e argamassa (2.934 m²)</th><td class="r">R$ 269.994</td><td class="r gain">eliminada</td></tr>
          <tr><th scope="row">Drywall: placa RU, parafusos, mão de obra, massa e fita</th><td class="r">R$ 92.933 (1.201 m²)</td><td class="r">R$ 227.033 (2.934 m²)</td></tr>
        </tbody>
        <tfoot><tr><th scope="row">Total</th><td class="r">R$ 545.291</td><td class="r">R$ 452.822</td></tr></tfoot>
      </table></div>
      <ul>
        <li><strong>Economia de R$ 92.469,</strong> cerca de 17%, ou perto de R$ 205 por unidade.</li>
        <li>Só na vedação do shaft, o custo caiu de R$ 362.927 para R$ 227.033, cerca de 37% a menos.</li>
        <li>O kit com estrutura custa mais por unidade (R$ 501,75 contra R$ 405,25). A conta fecha porque a alvenaria sai da obra.</li>
      </ul>
      <p class="small">O resultado varia conforme o projeto. Envie o seu para receber o comparativo da sua obra.</p>
    </article>
    <div>
      {sticky("Quer o comparativo da sua obra?", "Mande o projeto e o número de unidades por tipologia. A engenharia devolve a conta lado a lado.", "Pedir comparativo", f'<a class="btn btn-line" href="assets/docs/catalogo-tecnico-steel-wall.pdf" download>{I["download"]} Catálogo técnico</a>')}
    </div>
  </div>
</section>'''
    page("steel-wall", "Steel Wall: shaft modular bipartido | MYB Hidráulica",
         "Shaft modular bipartido em aço galvanizado que dispensa alvenaria e montantes. Estudo de 450 unidades: R$ 92.469 de economia, cerca de 17%.", body, ORG)


# ================================================================ PRODUTOS
PROD_GROUPS = [
    ("Kits hidráulicos", "TH Kits. Montados por tipologia, em PPR ou PE-RT, testados antes da entrega.", [
        ("kit-chuveiro-ppr", "Kit de chuveiro", "Registro ou misturador montados em quadro metálico. Versões para chuveiro elétrico e com aquecedor, para drywall ou alvenaria.", "PPR (CH001 a CH010) · PE-RT (CH011 a CH020)"),
        ("kits-ppr", "Kit área de serviço", "Pontos de tanque e máquina de lavar na cota do projeto, com as chapas de fixação que a obra precisa.", "Sob projeto, por tipologia"),
        ("chicote", "Kit chicote", "Sub-ramais flexíveis prontos para banho, cozinha, lavabo, varanda gourmet, filtro e geladeira.", "CHT001 a CHT012"),
        ("kits-registros", "Travessas", "Travessas de registro geral, vaso, ducha higiênica e lavatório, e travessas sob encomenda.", "TR001 a TR009"),
    ]),
    ("Estruturas metálicas", "TH Steel. Fabricadas na unidade de chapas da MYB em Cajamar.", [
        ("steel-wall-obra", "Steel Wall", "Shaft modular bipartido do piso ao teto que substitui alvenaria e montantes. Pedido de patente no INPI.", "Sob projeto"),
        ("parede-hidraulica", "Parede hidráulica", "Estrutura galvanizada do piso ao teto com travessas e chapas identificadas: aquecedor, tanque, esgoto do tanque, medidor de gás.", "Sob projeto"),
        ("chassi-lavatorio", "Kit chassi para lavatório", "Estrutura galvanizada com registros de água fria e quente, fixada na parede abaixo do lavatório.", "Recebe carenagem metálica ou plástica"),
    ]),
    ("Acabamento", "Peças que cobrem kits e pontos, com acesso para manutenção.", [
        ("carenagem-metalica", "Carenagem metálica para lavatório", "Caixa com furos para esgoto, água fria e água quente, que cobre o kit chassi.", "Linha CRM"),
        ("carenagem-plastica", "Carenagem plástica para lavatório", "Várias larguras, com rasgo central para o esgoto, ajustável na altura que o projeto pedir.", "Linha CRP"),
        ("carenagem-pia", "Carenagem da pia da cozinha", "Cobre os pontos de esgoto, água fria e água quente da pia.", "Sob tipologia"),
    ]),
]

SYSTEMS = [
    ("Acqua System (PPR)", "Água fria e quente por termofusão, 20 a 160 mm, PN12 a PN25."),
    ("Acqua System Flex (PE-RT tipo II e PE-Xa)", "Tubo flexível 16 a 32 mm, união por anel deslizante ou crimpagem."),
    ("Sigas Termofusão e Sigas Flex", "Gás natural e GLP em termoplástico com alma de aço e multicamada."),
    ("Sigas Air Tec", "Multicamada para linha frigorígena de ar-condicionado."),
    ("Duratop X e XR", "Esgoto de alta temperatura com junta deslizante; XR com desempenho acústico."),
    ("Duratop Sifonix", "Drenagem sifônica de águas pluviais para coberturas e galpões."),
    ("Tubotherm", "Piso aquecido em PE-RT termofundido, com coletores pré-montados."),
    ("Demafix", "Suportes de engenharia para fixação de prumadas e ramais, de 16 a 160 mm."),
    ("Tampas de inspeção", "Fechadas (TPF) e ventiladas (TPA), 300 × 200 e 500 × 300 mm, para shaft visitável."),
]


def build_produtos():
    hero = page_hero(None, [("index.html", "Início"), (None, "Produtos")], "Produtos.",
        "O que a MYB fabrica e o que fornece. Os kits e as estruturas são feitos sob projeto; os sistemas de tubulação são das linhas Tecnofluidos, que a MYB especifica e distribui pela TH Flex.",
        "Não achou o que procura?", f'<p>Muito do que a MYB fabrica é sob encomenda. <a href="contato.html">Envie o projeto</a> e a engenharia propõe a solução.</p>')
    groups = []
    for title, sub, items in PROD_GROUPS:
        cards = "".join(f'<article class="prod">{img(i[0], i[1], "(max-width: 620px) 100vw, (max-width: 900px) 50vw, 33vw")}<h3>{e(i[1])}</h3><p>{e(i[2])}</p><span class="meta">{e(i[3])}</span></article>' for i in items)
        groups.append(f'<section class="prod-group"><header><h2>{e(title)}</h2><p>{e(sub)}</p></header><div class="prod-list">{cards}</div></section>')
    sys_rows = "".join(f"<tr><th scope=\"row\">{e(a)}</th><td>{e(b)}</td></tr>" for a, b in SYSTEMS)
    body = f'''{hero}
<section class="section">
  <div class="wrap">
    {"".join(groups)}
    <section class="prod-group">
      <header><h2>Sistemas de tubulação</h2><p>TH Flex. Linhas Tecnofluidos, especificadas e fornecidas pela MYB com o restante do material da obra.</p></header>
      <div class="table-scroll"><table class="spec"><thead><tr><th scope="col">Linha</th><th scope="col">Aplicação</th></tr></thead><tbody>{sys_rows}</tbody></table></div>
      <p><a class="btn btn-line" href="materiais.html">{I["download"]} Baixar catálogos</a></p>
    </section>
  </div>
</section>'''
    page("produtos", "Produtos: kits, estruturas e sistemas | MYB Hidráulica",
         "Kits hidráulicos, Steel Wall, parede hidráulica, chassi, carenagens e sistemas de tubulação em PPR, PE-RT, Sigas e Duratop.", body, ORG)


# ================================================================ CENTRAL TÉCNICA
ARTICLES = {
"ppr-pert": '''<p>Não existe tubo melhor em absoluto. Existe o tubo certo para cada trecho. Em edifícios, a escolha costuma se dividir assim:</p>
<ul>
<li><strong>PPR</strong> é rígido e une por termofusão. Funciona muito bem em prumadas, barriletes e kits, onde a geometria é fixa e o trecho se repete. Existe em classes de pressão: PN12 só para água fria, PN20 e PN25 para fria e quente.</li>
<li><strong>PE-Xa</strong> é flexível, une por conexão mecânica e segue a ABNT NBR 15939. Atende bem a distribuição por manifold e os ramais longos.</li>
<li><strong>PE-RT tipo II</strong> também é flexível, segue a ISO 22391 e trabalha a 10 bar na água fria e 6 bar a 70 °C. É opaco, o que impede algas, e vai do registro ao ponto sem conexões no meio.</li>
</ul>
<p>Na prática, muitos projetos usam PPR até o kit e PE-RT do kit até o ponto de consumo. A ligação entre os dois é feita por adaptador de transição, nunca por termofusão direta.</p>''',
"termofusao": '''<p>Na termofusão, o tubo e a conexão de PPR são aquecidos ao mesmo tempo, a cerca de 260 °C, com uma ferramenta própria. Encaixados ainda quentes, os dois materiais se fundem e esfriam como uma peça só.</p>
<p>Por isso a junta não tem rosca, cola nem solda, e não depende de anel de vedação. O cuidado está no processo: tempo de aquecimento conforme o diâmetro, encaixe alinhado e sem girar, e tempo de resfriamento antes de mexer na peça.</p>
<p>Em trechos expostos ao sol, o PPR precisa de proteção contra UV. Onde há dilatação, a fixação precisa prever pontos fixos e deslizantes. E a ligação com registros e metais sempre passa por uma conexão de transição rosca-fusão.</p>''',
"sigas-cobre": '''<p>O Sigas Termofusão é um tubo com alma de aço, de no mínimo 0,8 mm, e capa de polietileno, de no mínimo 2,3 mm. O aço dá resistência mecânica; o polietileno protege contra corrosão. A união é por termofusão, sem selante e sem solda.</p>
<p>O sistema segue as ABNT NBR 17247-1 e 2, e a instalação segue a ABNT NBR 15526. Para levar o gás até o ponto de consumo, o Sigas Flex, multicamada PE-X / alumínio / PE-X, liga direto ao Termofusão e é prensado no final da montagem.</p>
<p>Há um efeito prático que a obra sente: o tubo não tem valor de sucata. Rede de cobre some do canteiro; rede de Sigas, não.</p>''',
"ar-sem-cobre": '''<p>A linha frigorígena de split, multi split e VRF tradicionalmente é feita em cobre. O Sigas Air Tec é um tubo multicamada PE-RT / alumínio / PE-RT, preto, para fluidos refrigerantes como R410A, R32, R22, R134A e R407A, de 14 a 20 mm, a 45 bar e de −40 a 95 °C, conforme a ASTM F3346-19.</p>
<p>Tratar a infraestrutura de ar-condicionado como sistema de tubulação desde o projeto permite levantá-la, especificá-la e entregá-la junto com água e gás. A compatibilidade final com cada equipamento deve ser conferida com o fabricante do ar-condicionado.</p>''',
"kit-cronograma": '''<p>No método convencional, o banheiro é montado no andar: o instalador mede, corta, une e testa, unidade por unidade. Com o kit, essa etapa acontece na fábrica, em série, e chega à obra pronta.</p>
<ul>
<li><strong>Menos tempo no andar tipo:</strong> o instalador fixa o kit na estrutura e liga.</li>
<li><strong>Menos variação:</strong> a cota do ponto sai igual em todas as unidades.</li>
<li><strong>Menos retrabalho:</strong> o kit passa por teste de estanqueidade antes de sair.</li>
<li><strong>Menos resíduo e perda:</strong> sobra de tubo e conexão fica na fábrica.</li>
</ul>
<p>O kit pode custar mais que o material solto. A comparação certa é com o custo total do trecho: material, mão de obra, perda, retrabalho e prazo.</p>''',
"shaft-visitavel": '''<p>Prumadas, registros e medidores ficam dentro do shaft por décadas. Se o shaft é fechado em alvenaria, qualquer manutenção vira quebra-quebra e reforma de acabamento.</p>
<p>O shaft visitável prevê acesso desde o projeto: tampas de inspeção nos pontos certos e estrutura que permita chegar à tubulação. No <a href="steel-wall.html">Steel Wall</a>, o módulo inteiro pode ser retirado e recolocado sem quebrar parede.</p>
<p>Pensar a manutenção na fase de projeto custa pouco. Corrigir depois, com o prédio ocupado, custa muito.</p>''',
}


def build_central():
    hero = page_hero(None, [("index.html", "Início"), (None, "Central técnica")], "Central técnica.",
        "Guias curtos sobre sistemas de tubulação em termoplásticos, normas e industrialização predial, escritos pela engenharia da MYB.",
        "Tem uma dúvida que não está aqui?", f'<p>Pergunte à engenharia pelo <a href="{wa("Olá! Tenho uma dúvida técnica:")}" target="_blank" rel="noopener">WhatsApp</a>. As perguntas mais frequentes viram guia.</p>')
    toc = "".join(f'<li><a href="#{g[0]}">{e(g[1])}</a></li>' for g in GUIDES)
    arts = "".join(f'<section id="{g[0]}" style="--c:var({g[2]})"><span class="tag" style="--c:var({g[2]})"><i></i>{e(g[3])}</span><h2 style="margin-top:.2em">{e(g[1])}</h2>{ARTICLES[g[0]]}</section><hr class="rule" style="margin:3rem 0">' for g in GUIDES)
    body = f'''{hero}
<section class="section-tight">
  <div class="wrap content-grid">
    <article class="prose">{arts}</article>
    <div>{sticky("Consultoria técnica", "Projetista ou engenheiro de obra? A engenharia da MYB ajuda na escolha do sistema e na compatibilização com a industrialização.", "Falar com a engenharia")}
      <nav aria-label="Guias" style="margin-top:1.5rem"><h3 style="font-size:1rem">Neste guia</h3><ul class="toc">{toc}</ul></nav></div>
  </div>
</section>'''
    page("central-tecnica", "Central técnica | MYB Hidráulica",
         "Guias técnicos sobre PPR, PE-RT, termofusão, Sigas, ar-condicionado sem cobre, kits industrializados e shaft visitável.", body, ORG)


# ================================================================ CASOS
def build_casos():
    hero = page_hero(None, [("index.html", "Início"), (None, "Casos")], "Projetos e casos.",
        "Mais de 220 obras fechadas com construtoras de São Paulo, de kits industrializados ao fornecimento completo de água e gás.",
        "Quer um caso parecido com a sua obra?", '<p>A engenharia mostra números de projetos com tipologia semelhante na reunião técnica.</p>')
    body = f'''{hero}
<section class="section">
  <div class="wrap split">
    <div>
      <h2>Shaft com Steel Wall em obra de 450 unidades</h2>
      <p class="lead">Residencial com 359 unidades com kit de chuveiro e kit de área de serviço e 91 unidades nas versões com aquecedor.</p>
      <p>O estudo comparou o modelo previsto, com shaft em alvenaria e drywall, com o modelo Steel Wall. Os kits com estrutura custaram R$ 43.425 a mais, mas a alvenaria do shaft saiu da obra: 2.934 m² de mão de obra, 36.900 blocos e a argamassa.</p>
      <table class="compare"><tbody>
        <tr><th scope="row">Modelo com alvenaria e drywall</th><td class="r num">R$ 545.291</td></tr>
        <tr><th scope="row">Modelo Steel Wall</th><td class="r num">R$ 452.822</td></tr>
      </tbody><tfoot><tr><th scope="row">Diferença</th><td class="r num gain">− R$ 92.469 (17%)</td></tr></tfoot></table>
      <p class="small" style="margin-top:1rem">O resultado varia conforme o projeto.</p>
      <p><a class="btn btn-navy" href="steel-wall.html">Ver o estudo completo {I["arrow"]}</a></p>
    </div>
    <figure>{img("steel-wall-obra", "Steel Wall instalado no shaft da obra", "(max-width: 900px) 100vw, 45vw", ratio="490/760")}</figure>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head"><h2>Obras atendidas</h2><p>Uma seleção das maiores obras fechadas pela MYB, por construtora.</p></div>
    <div class="table-scroll"><table class="spec" style="max-width:900px"><thead><tr><th scope="col">Obra</th><th scope="col">Construtora</th></tr></thead><tbody>{"".join(f"<tr><th scope='row'>{e(o)}</th><td>{e(b)}</td></tr>" for o, b in OBRAS)}</tbody></table></div>
  </div>
</section>
<section class="section bg-white">
  <div class="wrap">
    <div class="section-head"><h2>Entregas recentes</h2><p>Registros da fábrica e das entregas. Cada lote sai identificado por tipologia, pavimento e unidade.</p></div>
    <div class="mosaic">
      <figure class="m1">{img("kits-ppr-2", "Lote de kits de PPR prontos no galpão", "(max-width: 900px) 100vw, 42vw")}<figcaption>Lote de kits de PPR para residencial vertical.</figcaption></figure>
      <figure class="m2">{img("carga-kits", "Caminhão carregado com kits de água quente", "(max-width: 900px) 100vw, 33vw")}<figcaption>Carga de kits com tubulação de água quente.</figcaption></figure>
      <figure class="m3">{img("kits-pex", "Kits com tubos vermelhos estocados", "(max-width: 900px) 50vw, 25vw")}<figcaption>Kits em PE-RT aguardando expedição.</figcaption></figure>
      <figure class="m4">{img("parede-hidraulica-travessas", "Close das travessas identificadas da parede hidráulica", "(max-width: 900px) 50vw, 25vw")}<figcaption>Travessas identificadas da parede hidráulica.</figcaption></figure>
      <figure class="m5">{img("kit-obra-laser", "Kit instalado na obra e alinhado com laser", "(max-width: 900px) 100vw, 33vw")}<figcaption>Kit fixado e alinhado no andar tipo.</figcaption></figure>
    </div>
  </div>
</section>'''
    page("casos", "Projetos e casos | MYB Hidráulica",
         "Casos de obras atendidas pela MYB: Steel Wall em obra de 450 unidades com R$ 92.469 de economia, e entregas de kits industrializados.", body, ORG)


# ================================================================ MATERIAIS
def build_materiais():
    def size(p):
        return f"PDF, {os.path.getsize(os.path.join(ROOT, p)) / 1048576:.1f} MB".replace(".", ",")
    hero = page_hero(None, [("index.html", "Início"), (None, "Materiais")], "Catálogos e materiais técnicos.",
        "Catálogos, fichas e materiais de apoio para especificação e orçamento.",
        "Ficha técnica de um item específico?", f'<p>Peça à engenharia pelo <a href="{wa("Olá! Preciso da ficha técnica de:")}" target="_blank" rel="noopener">WhatsApp</a> ou pelo e-mail {EMAIL}.</p>')
    body = f'''{hero}
<section class="section">
  <div class="wrap" style="max-width:900px;margin-inline:auto">
    <ul class="downloads">
      <li><span class="ico">PDF</span><div><h3>Catálogo técnico Steel Wall</h3><p>Shaft modular bipartido: características, vistas, sequência de manutenção. {size("assets/docs/catalogo-tecnico-steel-wall.pdf")}.</p></div><a class="btn btn-navy" href="assets/docs/catalogo-tecnico-steel-wall.pdf" download>{I["download"]} Baixar</a></li>
      <li><span class="ico">PDF</span><div><h3>Catálogo geral MYB</h3><p>TH Kits, TH Flex e TH Steel: kits, códigos e sistemas de tubulação. {size("assets/docs/catalogo-myb.pdf")}.</p></div><a class="btn btn-navy" href="assets/docs/catalogo-myb.pdf" download>{I["download"]} Baixar</a></li>
      <li><span class="ico">BIM</span><div><h3>Bibliotecas BIM dos sistemas</h3><p>As bibliotecas BIM das linhas Acqua System, Sigas e Duratop são disponibilizadas pelo fabricante. A engenharia indica a versão certa para o seu projeto.</p></div><a class="btn btn-line" href="{wa("Olá! Preciso das bibliotecas BIM para o meu projeto.")}" target="_blank" rel="noopener">Solicitar</a></li>
      <li><span class="ico">DWG</span><div><h3>Pranchas de kits por tipologia</h3><p>Feitas para cada obra a partir do projeto do cliente. Envie o projeto para receber as pranchas de aprovação.</p></div><a class="btn btn-line" href="contato.html">Enviar projeto</a></li>
    </ul>
  </div>
</section>'''
    page("materiais", "Catálogos e materiais técnicos | MYB Hidráulica",
         "Baixe o catálogo técnico do Steel Wall e o catálogo geral MYB. Solicite bibliotecas BIM e pranchas de kits.", body, ORG)


# ================================================================ SOBRE
def build_sobre():
    hero = page_hero(None, [("index.html", "Início"), (None, "A MYB")], "Engenharia que começa no projeto.",
        "A MYB orienta, desenvolve e fornece soluções completas de instalações prediais para engenheiros, projetistas, construtoras e instaladoras.",
        "Onde estamos", "<p>Escritório no Butantã, em São Paulo, e fábrica em Cajamar (SP).</p>")
    body = f'''{hero}
<section class="section">
  <div class="wrap split">
    <div class="prose">
      <h2>O que a MYB faz</h2>
      <p>Recebemos o projeto hidráulico e de gás, fazemos o levantamento, propomos o que vale industrializar e fornecemos o resto do material. Tudo num fornecedor só, com uma engenharia que conhece a obra por dentro.</p>
      <p>Nosso foco são sistemas de tubulação em termoplásticos de alto desempenho para água quente, água fria, gás e ar-condicionado, e a industrialização das instalações prediais.</p>
      <h2>Três marcas, uma operação</h2>
      <ul>
        <li><strong>TH Kits:</strong> kits hidráulicos industrializados, sob projeto.</li>
        <li><strong>TH Flex:</strong> sistemas de tubulação das linhas Tecnofluidos: Acqua System, Sigas, Duratop, Tubotherm e Demafix.</li>
        <li><strong>TH Steel:</strong> estruturas e chapas metálicas da fábrica própria, incluindo o Steel Wall e as paredes hidráulicas.</li>
      </ul>
      <h2>A fábrica</h2>
      <p>Em Cajamar ficam a montagem dos kits e a fábrica de chapas. A capacidade é de até 20 mil kits por mês, e cada kit passa por teste de estanqueidade antes de sair.</p>
    </div>
    <figure>{img("fabrica-linha", "Vista do alto da linha de montagem de kits na fábrica de Cajamar", "(max-width: 900px) 100vw, 45vw")}<figcaption>Linha de montagem em Cajamar.</figcaption></figure>
  </div>
</section>
<section class="section bg-white">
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
         "Conheça a MYB: engenharia, consultoria técnica e fábrica própria de kits e estruturas em Cajamar (SP).", body, ORG)


# ================================================================ CONTATO
def build_contato():
    hero = page_hero(None, [("index.html", "Início"), (None, "Contato")], "Fale com a engenharia.",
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
      <div class="field"><label for="f-cargo">Cargo ou função</label><select id="f-cargo" name="cargo"><option value="">Selecione</option><option>Engenharia de obra</option><option>Suprimentos ou compras</option><option>Coordenação de instalações</option><option>Projetista</option><option>Instaladora</option><option>Outro</option></select></div>
      <div class="field"><label for="f-tel">WhatsApp</label><input id="f-tel" name="telefone" type="tel" inputmode="tel" autocomplete="tel" placeholder="(11) 90000-0000" required><span class="err" id="e-tel"></span></div>
      <div class="field full"><label for="f-email">E-mail</label><input id="f-email" name="email" type="email" autocomplete="email" required><span class="err" id="e-email"></span></div>
      <fieldset class="field full"><legend>Segmentos</legend><div class="choices">{segs}</div></fieldset>
      <div class="field"><label for="f-cidade">Cidade da obra</label><input id="f-cidade" name="cidade" autocomplete="address-level2"></div>
      <div class="field"><label for="f-unid">Número de unidades</label><input id="f-unid" name="unidades" inputmode="numeric" placeholder="Ex.: 240"><span class="hint">Aproximado, somando as torres.</span></div>
      <div class="field full"><label for="f-msg">Conte sobre a obra ou a dúvida</label><textarea id="f-msg" name="mensagem" placeholder="Fase da obra, tipologias, prazo para o material no canteiro…"></textarea></div>
      <p class="small full" style="grid-column:1/-1;margin:0">O projeto em PDF ou DWG pode ser enviado na conversa do WhatsApp que abre ao enviar, ou para {EMAIL}.</p>
      <div class="form-status" id="f-status" role="status" aria-live="polite"></div>
      <div class="full" style="grid-column:1/-1"><button class="btn btn-navy" type="submit">{I["wa"]} Enviar pelo WhatsApp</button></div>
    </form>
    <div class="contact-cards">
      <div><h3>WhatsApp da engenharia</h3><p><a href="{wa()}" target="_blank" rel="noopener">{WA_FMT}</a></p></div>
      <div><h3>Telefone</h3><p><a href="tel:+551130310808">{TEL}</a></p></div>
      <div><h3>E-mail</h3><p><a href="mailto:{EMAIL}">{EMAIL}</a></p></div>
      <div><h3>Escritório</h3><p>Av. Vital Brasil, 305, sala 805, Butantã, São Paulo, SP</p></div>
      <div><h3>Fábrica</h3><p>R. Alfredo Del Vigna, 198, Jordanésia, Cajamar, SP</p></div>
      <div><h3>Horário</h3><p>Seg. a qui. 8h às 18h · sex. 8h às 17h</p></div>
    </div>
  </div>
</section>'''
    page("contato", "Contato e envio de projeto | MYB Hidráulica",
         "Envie seu projeto hidráulico ou de gás para levantamento e proposta, ou fale com a engenharia da MYB pelo WhatsApp (11) 98820-0543.", body, ORG)


def build_misc():
    with open(os.path.join(ROOT, "assets/img/favicon.svg"), "w") as f:
        f.write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" rx="7" fill="#18293b"/><rect x="4" y="9" width="7" height="14" rx="2" fill="#2f6be0"/><rect x="12.5" y="9" width="7" height="14" rx="2" fill="#149ea8"/><rect x="21" y="9" width="7" height="14" rx="2" fill="#5e4fd6"/></svg>')
    pages = ["", "steel-wall.html", "produtos.html", "central-tecnica.html", "casos.html", "materiais.html", "sobre.html", "contato.html"] + [s[0] + ".html" for s in SEGMENTS]
    with open(os.path.join(ROOT, "sitemap.xml"), "w") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f"<url><loc>{SITE}/{p}</loc></url>" for p in pages) + "</urlset>\n")
    with open(os.path.join(ROOT, "robots.txt"), "w") as f:
        f.write(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")


if __name__ == "__main__":
    build_home(); build_segments(); build_steel_wall(); build_produtos(); build_central(); build_casos(); build_materiais(); build_sobre(); build_contato(); build_misc()
    print("ok")
