"""Gera posts/carrosséis de feed MYB (1080x1350 JPG) no visual dos posts de dezembro.
Uso: python3 gen_feed.py <pasta_saida>
"""
import base64, io, os, sys
from PIL import Image
from playwright.sync_api import sync_playwright

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
F = "midia/acervo-fabrica/fotos/"
F10 = F + "2026-12-10/"


def img(p, crop=None):
    im = Image.open(os.path.join(REPO, p)).convert("RGB")
    if crop:  # (cx, cy, frac) em fração da imagem
        cx, cy, fr = crop
        w, h = im.size; cw, ch = int(w * fr), int(w * fr * 0.75)
        x = max(0, min(w - cw, int(cx * w - cw / 2))); y = max(0, min(h - ch, int(cy * h - ch / 2)))
        im = im.crop((x, y, x + cw, y + ch))
    im.thumbnail((1600, 1600))
    b = io.BytesIO(); im.save(b, "JPEG", quality=90)
    return "data:image/jpeg;base64," + base64.b64encode(b.getvalue()).decode()


CSS = """
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1350px;overflow:hidden;font-family:Montserrat;color:#fff;position:relative}
.blue{background:linear-gradient(160deg,#0f2a5c 0%,#2546b8 55%,#6a3fd1 100%)}
.navy{background:linear-gradient(170deg,#0d1f3c 0%,#13306a 60%,#1d3f8f 100%)}
.yellow{background:linear-gradient(160deg,#ffd23f 0%,#ffb31a 60%,#ff9a1a 100%);color:#0d1f3c}
.hdr{position:absolute;top:56px;left:60px;right:60px;display:flex;align-items:center;gap:10px;font:500 30px Inter}
.hdr b{width:40px;height:40px;border-radius:8px;display:flex;align-items:center;justify-content:center;font:800 24px Montserrat;color:#fff}
.hdr .pg{margin-left:auto;font:600 28px Inter}
.foot{position:absolute;bottom:50px;left:60px;right:60px;display:flex;font:700 28px Montserrat}
.foot span:last-child{margin-left:auto;font-weight:600}
.frame{position:absolute;left:60px;right:60px;top:140px;border-radius:30px;border:6px solid #ffc20e;overflow:hidden;background:#fff}
.frame div{width:100%;height:100%;background-size:cover;background-position:center}
.full{position:absolute;inset:0;background-size:cover;background-position:center}
.shade{position:absolute;inset:0;background:linear-gradient(rgba(10,20,45,.35),rgba(10,20,45,.1) 30%,rgba(10,20,45,.9) 62%,#0d1f3c)}
.txt{position:absolute;left:60px;right:60px}
.tag{display:inline-block;background:#ffc20e;color:#0d1f3c;font:800 30px Montserrat;padding:8px 18px;letter-spacing:1px;margin-bottom:22px}
.yellow .tag{background:#0d1f3c;color:#ffc20e}
h1{font:900 74px/1.08 Montserrat;letter-spacing:-1px}
h1 em{font-style:normal;color:#ffc20e;display:block}
.yellow h1 em{color:#fff}
p.s{font:600 36px/1.35 Inter;margin-top:22px}
ul{list-style:none;margin-top:26px}
li{font:600 34px/1.3 Inter;margin:14px 0;display:flex;gap:16px;align-items:flex-start}
li i{flex:none;width:40px;height:40px;border-radius:50%;background:#ffc20e;color:#0d1f3c;font:900 26px Montserrat;display:flex;align-items:center;justify-content:center;font-style:normal;margin-top:2px}
.box li i{background:transparent;border:4px solid #ffc20e;border-radius:8px}
.yellow .box li i{border-color:#0d1f3c}
.yellow ul:not(.box) li i{background:#0d1f3c;color:#ffc20e}
.yellow li{font-size:40px;margin:22px 0}
.wa{display:inline-block;background:#0d1f3c;color:#ffc20e;font:900 46px Montserrat;padding:22px 40px;border-radius:60px;margin-top:34px}
.big{font:900 260px/1 Montserrat;color:#ffc20e}
.grid{display:flex;gap:20px;margin-top:30px}
.grid div{flex:1}
.grid .ph{height:330px;border-radius:20px;background-size:cover;background-position:center;border:4px solid #ffc20e}
.grid p{font:700 28px/1.25 Inter;margin-top:14px}
"""


def page(theme, pg, body):
    hdr = (f'<div class="hdr"><b style="background:#2f6bff">M</b><b style="background:#1fb5a8">Y</b>'
           f'<b style="background:#6a4bdc">B</b><span style="margin-left:6px">Soluções para sua obra</span><span class="pg">{pg}</span></div>')
    foot = '<div class="foot"><span>@myb.hidraulica</span><span></span></div>'
    return theme, hdr + body + foot


def checks(items, box=False):
    return f'<ul class="{"box" if box else ""}">' + "".join(f"<li><i>{'' if box else '✓'}</i><span>{x}</span></li>" for x in items) + "</ul>"


PIECES = {}

# N1 — 25/12 Feliz Natal
PIECES["N1_Natal"] = [page("blue", "1/1",
    f'<div class="frame" style="height:640px"><div style="background-image:url({img(F + "kits_pex_vermelho_estoque.jpg")})"></div></div>'
    '<div class="txt" style="top:830px"><span class="tag">FELIZ NATAL</span><h1>Boas festas<em>da família MYB.</em></h1>'
    '<p class="s">Obrigado por cada obra que construímos juntos em 2026. Que 2027 venha com muitas entregas no prazo.</p></div>')]

# N2 — 27/12 Adivinha a peça (5 slides)
q = [(F10 + "carenagem-metalica-lavatorio/carenagem_metalica_lavatorio_01.jpg", (0.5, 0.33, 0.55)),
     (F10 + "kit-chassi-lavatorio/kit_chassi_lavatorio_02.jpg", (0.5, 0.42, 0.45)),
     (F + "2026-12-09/carenagens/carenagem_u_rasgo_01.jpg", (0.62, 0.27, 0.45))]
names = ["Carenagem metálica para lavatório", "Kit chassi para lavatório", "Carenagem plástica para lavatório"]
s = [page("yellow", "1/5", '<div class="txt" style="top:300px"><span class="tag">DESAFIO</span><h1 style="font-size:110px">Adivinha<em>a peça.</em></h1>'
          '<p class="s" style="font-size:42px">3 detalhes de produtos MYB.<br>Comenta o seu palpite (1, 2 e 3) antes de chegar no último slide. 👀</p></div>')]
for k, (p, c) in enumerate(q, 1):
    s.append(page("navy", f"{k + 1}/5",
        f'<div class="frame" style="height:820px"><div style="background-image:url({img(p, c)})"></div></div>'
        f'<div class="txt" style="top:1010px"><span class="tag">PEÇA {k}</span><h1 style="font-size:60px">Que peça é essa?<em>Comenta: {k} = …</em></h1></div>'))
grid = "".join(f'<div><div class="ph" style="background-image:url({img(p)})"></div><p>{k}. {n}</p></div>' for k, ((p, _), n) in enumerate(zip(q, names), 1))
s.append(page("yellow", "5/5", f'<div class="txt" style="top:150px"><span class="tag">RESPOSTAS</span><h1 style="font-size:64px">Quantas você acertou?</h1>'
              f'<div class="grid">{grid}</div><p class="s" style="font-size:32px">O kit chassi fica abaixo do lavatório; a carenagem cobre e dá o acabamento.</p>'
              '<div class="wa">WhatsApp (11) 98820-0543</div></div>'))
PIECES["N2_Adivinha_a_Peca"] = s

# N3 — 30/12 Checklist 2027 (7 slides)
sw = "midia/2026-12/sw_4.jpg"
c = [page("blue", "1/7", f'<div class="full" style="background-image:url({img(F + "linha_montagem_vista_aerea.jpg")})"></div><div class="shade"></div>'
          '<div class="txt" style="top:760px"><span class="tag">CHECKLIST 2027</span><h1>5 decisões de hidráulica<em>antes da obra começar.</em></h1>'
          '<p class="s">Salva e manda pro engenheiro da obra. 📌</p></div>')]
items = [("1", "Qual sistema?", "PPR, PEX ou PE-RT. A escolha muda conexão, montagem e custo por unidade.", F + "kits_ppr_verde_01.jpg", None),
         ("2", "Montar no canteiro ou receber pronto?", "Kit montado e testado na fábrica chega igual em toda unidade.", F + "kits_registros_estoque_02.jpg", None),
         ("3", "Como fechar o shaft?", "Alvenaria ou estrutura metálica do piso ao teto, como o Steel Wall.", sw, (0.5, 0.33, 0.9)),
         ("4", "Como vai ser a manutenção?", "Shaft visitável com tampa de inspeção: abre, inspeciona e fecha, sem quebrar parede.", F + "2026-12-11/tampa_inspecao_plastica_shaft.jpg", None),
         ("5", "Quantos fornecedores?", "Kit, estrutura e material hidráulico e de gás num fornecedor só = menos ponta solta.", F + "carga_caminhao_kits_azuis_placa_borrada.jpg", None)]
for k, (n, t, d, p, cr) in enumerate(items, 2):
    c.append(page("navy", f"{k}/7", f'<div class="frame" style="height:640px"><div style="background-image:url({img(p, cr)})"></div></div>'
                  f'<div class="txt" style="top:830px"><span class="tag">DECISÃO {n}</span><h1 style="font-size:62px">{t}</h1><p class="s">{d}</p></div>'))
c.append(page("yellow", "7/7", '<div class="txt" style="top:300px"><span class="tag">2027 COMEÇA NO PROJETO</span><h1 style="font-size:84px">A MYB ajuda<em>nas 5 decisões.</em></h1>'
              '<p class="s">Mande o projeto: a nossa engenharia faz o levantamento e você recebe a proposta com o kit sob medida.</p>'
              '<div class="wa">WhatsApp (11) 98820-0543</div></div>'))
PIECES["N3_Checklist_2027"] = c

# N4 — 31/12 Feliz 2027
PIECES["N4_Feliz_2027"] = [page("blue", "1/1",
    '<div class="txt" style="top:220px"><div class="big">2027</div><span class="tag" style="margin-top:30px">FELIZ ANO NOVO</span>'
    '<h1>Que venham<em>as obras.</em></h1><p class="s">Obrigado a cada construtora, engenheiro e instalador que construiu com a MYB em 2026. A gente se vê nos canteiros.</p></div>')]

# N5 — 01/01 Metas 2027 da obra
PIECES["N5_Metas_2027"] = [page("yellow", "1/1",
    '<div class="txt" style="top:170px"><span class="tag">METAS 2027 DA OBRA</span><h1 style="font-size:70px">Qual você vai<em>cumprir?</em></h1>'
    + checks(["Zero quebra-quebra no shaft", "Hidráulica igual em toda unidade", "Cronograma sem atraso de instalação",
              "Menos sobra de material no canteiro", "Um fornecedor só para kit, estrutura e material", "Mandar o projeto pra MYB 😉"], box=True)
    + '<p class="s" style="font-size:32px">Comenta aqui a sua meta pra 2027 👇</p></div>')]

# N6 — 03/01 A obra volta
PIECES["N6_Volta_as_Obras"] = [page("blue", "1/1",
    f'<div class="frame" style="height:620px"><div style="background-image:url({img(F + "carga_caminhao_kits_vermelhos_placa_borrada.jpg")})"></div></div>'
    '<div class="txt" style="top:810px"><span class="tag">AMANHÃ, 04/01</span><h1>A obra volta.<em>A MYB também.</em></h1>'
    + checks(["Atendimento a partir de segunda, 04/01", "Fábrica pronta para os pedidos de 2027", "Mande o projeto: WhatsApp (11) 98820-0543"]) + '</div>')]


def render(out):
    os.makedirs(out, exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1080, "height": 1350})
        for name, slides in PIECES.items():
            for k, (theme, body) in enumerate(slides, 1):
                pg.set_content(f"<html><head><meta charset='utf-8'><style>{CSS}</style></head><body class='{theme}'>{body}</body></html>")
                pg.wait_for_timeout(200)
                fn = os.path.join(out, f"MYB_{name}_{k:02d}.png" if len(slides) > 1 else f"MYB_{name}.png")
                pg.screenshot(path=fn)
                Image.open(fn).convert("RGB").save(fn[:-4] + ".jpg", quality=92); os.remove(fn)
                print(fn[:-4] + ".jpg")
        b.close()


if __name__ == "__main__":
    render(sys.argv[1])
