"""Série Técnica MYB × Tecnofluidos (11/01 a 05/02/2027) — posts e carrosséis de feed.
Uso: python3 serie_tecnica.py <saida>   (os 4 Reels ficam em tools/reels/serie_tecnica_reels.py)
Fonte dos números: claude/tecnofluidos-base-tecnica-completa.md (manuais Tecnofluidos).
"""
import sys
import gen_feed as g
from gen_feed import page, img, checks, F

T = F + "2026-11-24-tratadas/"
F9 = F + "2026-12-09/"
C = "midia/catalogos/myb/"
WA = '<div class="wa">WhatsApp (11) 99377-7793</div>'
EXTRA = """<style>
.tb{width:100%;border-collapse:collapse;margin-top:26px}
.tb th{background:#ffc20e;color:#0d1f3c;padding:16px 18px;font:800 32px Montserrat;text-align:left}
.tb td{padding:18px 18px;border-bottom:2px solid rgba(255,255,255,.18);font:700 38px Inter}
.tb td:first-child{font-weight:800}
.tb tr.hl td{background:rgba(255,194,14,.18);color:#ffc20e}
.vs{display:flex;gap:24px;margin-top:30px}
.vs>div{flex:1;border-radius:24px;padding:28px;background:rgba(255,255,255,.08);border:4px solid rgba(255,255,255,.25)}
.vs>div.win{border-color:#ffc20e;background:rgba(255,194,14,.12)}
.vs b{display:block;font:900 48px Montserrat;margin-bottom:12px}
.vs .n{font:900 92px/1 Montserrat;color:#ffc20e;margin:8px 0;white-space:nowrap}
.vs p{font:600 34px/1.3 Inter}
.bar{height:26px;border-radius:13px;background:rgba(255,255,255,.15);margin:18px 0 6px;overflow:hidden}.bar i{display:block;height:100%;background:#ffc20e;border-radius:13px}
.ctr{top:150px!important;bottom:120px;display:flex;flex-direction:column;justify-content:center}
.ctr p.s{font-size:46px}.ctr li{font-size:42px}
.cov{top:auto!important;bottom:130px}
.stripe{height:34px;border-radius:17px;margin:12px 0 6px}
.step{font:900 150px/1 Montserrat;color:#ffc20e}
.chips{display:flex;flex-wrap:wrap;gap:14px;margin-top:24px}
.chips span{background:rgba(255,255,255,.12);border:3px solid #ffc20e;border-radius:40px;padding:10px 22px;font:700 30px Inter}
.note{font:600 26px/1.3 Inter;opacity:.85;margin-top:26px}
h1{text-wrap:balance}p.s{text-wrap:pretty}
svg.ic{width:1.05em;height:1.05em;vertical-align:-0.18em;margin-left:6px}
svg.x{width:.82em;height:.82em;vertical-align:-0.08em;margin-right:16px}
li i{font-size:0!important;background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'%3E%3Cpath d='M6 12.5l4 4 8-9' fill='none' stroke='%230d1f3c' stroke-width='3.2' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E")!important;background-size:70%!important;background-repeat:no-repeat!important;background-position:center!important}
.yellow li i{background-color:#0d1f3c!important;background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'%3E%3Cpath d='M6 12.5l4 4 8-9' fill='none' stroke='%23ffc20e' stroke-width='3.2' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E")!important}
.frame{box-shadow:0 18px 40px rgba(0,0,0,.35)}
.vs>div{box-shadow:0 14px 30px rgba(0,0,0,.25)}
.ctr h1{margin-bottom:6px}
.ctr .vs{margin-top:40px}
.ctr .tb{margin-top:36px}
</style>"""


def P(theme, pg, body):
    return page(theme, pg, EXTRA + body)


COVERS = {}


def cover(n, tag, h1, sub, size=96):
    foto, crop = COVERS[tag]
    return P("navy", f"1/{n}", f'<div class="full" style="background-image:url({img(foto, crop)})"></div><div class="shade"></div>'
             f'<div class="txt cov"><span class="tag">{tag}</span><h1 style="font-size:{size}px">{h1}</h1>'
             f'<p class="s" style="font-size:40px">{sub}</p></div>')


def photo(pg, foto, tag, h1, sub="", crop=None, h=620, size=60):
    return P("navy", pg, f'<div class="frame" style="height:{h}px"><div style="background-image:url({img(foto, crop)})"></div></div>'
             f'<div class="txt" style="top:{h + 190}px"><span class="tag">{tag}</span><h1 style="font-size:{size}px">{h1}</h1>'
             + (f'<p class="s" style="font-size:38px">{sub}</p>' if sub else "") + '</div>')


def text(pg, tag, h1, inner="", top=200, size=70, theme="navy"):
    return P(theme, pg, f'<div class="txt ctr"><div><span class="tag">{tag}</span></div><h1 style="font-size:{int(size * 1.3)}px">{h1}</h1>{inner}</div>')


def vs(a, an, at, b, bn, bt, win="a", vals=None):
    ba = bb = ""
    if vals:  # barras com base zero, proporcionais ao valor real
        m = max(vals)
        ba, bb = (f'<div class="bar"><i style="width:{100 * v / m:.0f}%"></i></div>' for v in vals)
    return (f'<div class="vs"><div class="{"win" if win in ("a", "both") else ""}"><b>{a}</b><div class="n">{an}</div>{ba}<p>{at}</p></div>'
            f'<div class="{"win" if win in ("b", "both") else ""}"><b>{b}</b><div class="n">{bn}</div>{bb}<p>{bt}</p></div></div>')


def table(head, rows, hl=()):
    h = "".join(f"<th>{x}</th>" for x in head)
    r = "".join(f'<tr class="{"hl" if i in hl else ""}">' + "".join(f"<td>{c}</td>" for c in row) + "</tr>" for i, row in enumerate(rows))
    return f'<table class="tb"><tr>{h}</tr>{r}</table>'


X = {}
COVERS.update({
    "ANTES DE ESPECIFICAR": (T + "carga_van_kits_chuveiro_pert.jpg", None),
    "CRIMPAGEM PERT": (T + "kit_chuveiro_pert_estrutura_galvanizada.jpg", None),
    "GUARDA NO CELULAR": (C + "fabrica_kits_ppr_verdes.jpg", None),
    "NÃO FAÇA": (T + "fabrica_kits_ppr_verde.jpg", None),
    "GÁS · SIGAS TERMOFUSÃO": (C + "sigas_termofusao_fotos_instalacao.jpg", None),
    "GÁS · SIGAS FLEX": (C + "sigas_flex_rolos.jpg", None),
    "ESGOTO": (C + "duratop_linha_produtos.jpg", None),
    "MASTER KIT": (T + "fabrica_kits_registros_estoque_02.jpg", None),
    "AR-CONDICIONADO": (T + "fabrica_linha_montagem_vista_aerea.jpg", None),
})

# ── Semana A: PERT ─────────────────────────────────────────────
# T02 — Ter 12/01 — Carrossel PERT × PEX (7)
X["T02_PERT_x_PEX"] = [
    cover(7, "ANTES DE ESPECIFICAR", 'Tubo flexível:<em>compare estes 6 pontos.</em>', "PERT × PEX, com os números do fabricante. Arrasta <svg class=ic viewBox=\"0 0 24 24\"><path d=\"M4 12h15m-6-6 6 6-6 6\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2.6\" stroke-linecap=\"round\" stroke-linejoin=\"round\"/></svg>"),
    text("2/7", "1 · GARANTIA", 'Só um tem<em>apólice de seguro.</em>', vs("PERT", "50", "anos de garantia, com apólice de seguro", "PEX", "30", "anos de garantia", "a", vals=(50, 30)), top=230),
    text("3/7", "2 · LUZ", 'Tubo opaco<em>não cria alga.</em>', vs("PERT", "<0,2%", "da luz passa pelo azul e pelo vermelho", "PEX", "branco", "tubo branco (PE-Xa)", "a"), top=230),
    text("4/7", "3 · CURVA", 'Dobra mais fechado<em>a frio.</em>', vs("PERT", "5×", "o diâmetro de raio mínimo", "PEX", "6×", "o diâmetro de raio mínimo", "a")
         + table(["Tubo", "Raio mínimo PERT"], [["16 mm", "80 mm"], ["20 mm", "100 mm"], ["25 mm", "125 mm"], ["32 mm", "160 mm"]]), top=170, size=62),
    text("5/7", "4 · ALONGAMENTO", 'Estica muito<em>antes de romper.</em>', vs("PERT", "780%", "de alongamento na ruptura", "PEX", "400%", "de alongamento na ruptura", "a", vals=(780, 400)), top=230),
    photo("6/7", T + "kit_chuveiro_pert_estrutura_galvanizada.jpg", "5 · COR", 'Azul é fria.<em>Vermelho é quente.</em>', "No PERT a cor separa as linhas na hora da instalação. Sem erro de ligação."),
    text("7/7", "6 · RECICLÁVEL", 'PERT não é reticulado:<em>dá pra reciclar.</em>',
         checks(["Garantia de 50 anos com seguro", "Opaco: sem alga", "Curva 5× o diâmetro", "Alongamento de 780%", "Cor separa fria e quente"])
         + WA + '<p class="note">Salva e manda pro projetista. Fonte: manual Acqua System Flex (Tecnofluidos).</p>', top=170, size=66),
]

# T03 — Qua 13/01 — Post "< 0,2%"
X["T03_PERT_Menos_de_0_2"] = [P("blue", "1/1",
    '<div class="txt" style="top:200px"><span class="tag">VOCÊ SABIA?</span>'
    '<h1 style="font-size:60px">Por que o tubo PERT é azul e vermelho, e não transparente?</h1>'
    '<div class="big" style="font-size:240px;margin-top:30px">&lt;0,2%</div>'
    '<h1 style="font-size:54px">da luz atravessa o PERT azul e o vermelho.<em>Sem luz, não nasce alga dentro do tubo.</em></h1>'
    '<p class="note">E a cor ainda separa água fria e quente. Fonte: manual Acqua System Flex.</p></div>')]

# T04 — Qui 14/01 — Carrossel crimpagem PERT (6)
X["T04_Crimpagem_PERT_5_Passos"] = [
    cover(6, "CRIMPAGEM PERT", 'O detalhe que segura a água<em>fica por dentro.</em>', "5 passos da crimpagem com abraçadeira de orelha. Salva pra equipe <svg class=ic viewBox=\"0 0 24 24\"><path d=\"M4 12h15m-6-6 6 6-6 6\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2.6\" stroke-linecap=\"round\" stroke-linejoin=\"round\"/></svg>", 88),
    photo("2/6", T + "kit_chuveiro_pert_estrutura_galvanizada.jpg", "O SEGREDO", 'Toda abraçadeira tem<em>um anel plástico por dentro.</em>',
          "Ele protege o tubo: o metal não corta nem marca o PERT. Não existe crimpagem de PERT sem ele."),
    text("3/6", "PASSOS 1 E 2", 'Cortar o tubo<em>e colocar a abraçadeira.</em>',
         '<div class="step">1</div><p class="s">Corte reto, no esquadro.</p><div class="step" style="margin-top:20px">2</div><p class="s">Passe a abraçadeira (com o anel plástico) no tubo antes de encaixar.</p>', top=180),
    text("4/6", "PASSOS 3 E 4", 'Encaixar até o fim<em>e posicionar.</em>',
         '<div class="step">3</div><p class="s">Empurre o tubo na conexão até o batente.</p><div class="step" style="margin-top:20px">4</div><p class="s">Leve a abraçadeira até a posição certa sobre a conexão.</p>', top=180),
    text("5/6", "PASSO 5", 'Fechar a orelha<em>com o alicate.</em>',
         '<div class="step">5</div><p class="s">Feche por completo: o alicate só solta quando a orelha está totalmente fechada.</p>'
         '<p class="s">Depois, inspecione cada união antes do teste de pressão.</p>', top=200),
    text("6/6", "ATENÇÃO", 'Crimpagem e anel deslizante<em>não se misturam.</em>',
         checks(["Conexão de crimpagem só com abraçadeira", "Conexão de anel só com anel deslizante", "Teste de pressão antes de fechar a parede"])
         + WA + '<p class="note">Fonte: manual Acqua System Flex (Tecnofluidos).</p>', theme="yellow", top=220, size=70),
]

# T05 — Sex 15/01 — Post tabela "Quanto o PERT aguenta?"
X["T05_Quanto_o_PERT_Aguenta"] = [P("navy", "1/1",
    '<div class="txt" style="top:160px"><span class="tag">SALVA PRO PROJETISTA</span>'
    '<h1 style="font-size:68px">10 bar na fria.<em>6 bar na quente, a 70 °C.</em></h1>'
    + table(["Temperatura", "Pressão máx. PERT"], [["20 °C", "12,7 bar"], ["40 °C", "10,4 bar"], ["60 °C", "8,1 bar"], ["70 °C", "7,0 bar"], ["80 °C", "6,4 bar"], ["95 °C", "5,4 bar"]], hl=(0, 3))
    + '<p class="s" style="font-size:32px">Por 50 anos, com fator de segurança 1,5. No ensaio, o tubo passou 1 ano a 110 °C sob pressão.</p>'
    '<p class="note">PE-RT tipo II · manual Acqua System Flex (Tecnofluidos).</p></div>')]

# ── Semana B: Termofusão / PPR ─────────────────────────────────
# T07 — Ter 19/01 — Carrossel tabela de termofusão (5)
HD = ["Ø mm", "Aquece", "Encaixe", "Esfria"]
X["T07_Tabela_Termofusao"] = [
    cover(5, "GUARDA NO CELULAR", 'A tabela de termofusão<em>que todo instalador devia ter.</em>', "PPR a 260 °C, de 20 a 160 mm. Arrasta <svg class=ic viewBox=\"0 0 24 24\"><path d=\"M4 12h15m-6-6 6 6-6 6\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2.6\" stroke-linecap=\"round\" stroke-linejoin=\"round\"/></svg>", 84),
    text("2/5", "20 A 40 MM", 'Ramais<em>e sub-ramais</em>', table(HD, [["20", "5 s", "4 s", "2 min"], ["25", "7 s", "4 s", "2 min"], ["32", "8 s", "6 s", "4 min"], ["40", "12 s", "6 s", "4 min"]], hl=(0,)), top=200),
    text("3/5", "50 A 90 MM", 'Barriletes<em>e colunas</em>', table(HD, [["50", "18 s", "6 s", "4 min"], ["63", "24 s", "8 s", "6 min"], ["75", "30 s", "8 s", "6 min"], ["90", "40 s", "8 s", "6 min"]]), top=200),
    text("4/5", "110 A 160 MM", 'Prumadas<em>e redes</em>', table(HD, [["110", "50 s", "10 s", "8 min"], ["125", "58 s", "11 s", "10 min"], ["160", "80 s", "15 s", "15 min"]]), top=200),
    text("5/5", "ATENÇÃO NO FRIO", 'Abaixo de 10 °C,<em>aquece 50% a mais.</em>',
         checks(["Termofusor a 260 °C (±10)", "Limpe com álcool e marque a inserção", "Não mexa na junta durante o resfriamento"])
         + WA + '<p class="note">Fonte: manual Acqua System Termofusão (Tecnofluidos).</p>', theme="yellow", top=220, size=76),
]

# T08 — Qua 20/01 — Post "A cor da linha diz a pressão"
def linha(cor_tubo, cor_linha, nome, uso):
    return (f'<div style="margin:26px 0"><div class="stripe" style="background:{cor_tubo};border:3px solid rgba(255,255,255,.3);'
            f'background-image:repeating-linear-gradient(90deg,transparent 0 120px,{cor_linha} 120px 200px)"></div>'
            f'<p class="s" style="margin-top:10px"><b style="color:#ffc20e">{nome}</b> · {uso}</p></div>')
X["T08_Cor_da_Linha_PPR"] = [P("navy", "1/1",
    f'<div class="frame" style="height:420px"><div style="background-image:url({img(T + "fabrica_kits_ppr_verde.jpg")})"></div></div>'
    '<div class="txt" style="top:600px"><span class="tag">OLHA ANTES DE USAR</span>'
    '<h1 style="font-size:58px">A linha do tubo PPR<em>diz se aguenta água quente.</em></h1>'
    + linha("#f4f4f4", "#2f6bff", "PN12", "branco, linhas azuis: só água fria")
    + linha("#c9cdd3", "#e23b3b", "PN20", "prata, linhas vermelhas: quente e fria")
    + linha("#d9b45a", "#e23b3b", "PN25", "dourado, linhas vermelhas: quente de alta exigência")
    + '</div>')]

# T09 — Qui 21/01 — Carrossel "7 erros que estragam uma termofusão" (8)
ERROS = [("Fundir com água no tubo", "O vapor cria bolha e a junta não fecha."),
         ("Cortar com serra", "Use tesoura corta-tubo: corte reto e sem rebarba."),
         ("Passar da marca de inserção", "Marque a profundidade antes. Passou, estrangula a passagem."),
         ("Maçarico no lugar do soprador", "Chama direta queima o PPR por fora e não aquece por dentro."),
         ("Bater no tubo frio", "Impacto no frio trinca o tubo sem você ver."),
         ("Empilhar acima de 1,5 m", "Os tubos de baixo deformam e perdem a ovalização."),
         ("Estocar ao sol", "Estoque coberto. Trecho aparente: proteção UV.")]
fotos9 = [T + "fabrica_kits_ppr_verde.jpg", C + "acqua_system_ppr_linha_produtos.jpg", C + "acqua_system_ppr_fotos_obra.jpg",
          C + "fabrica_kits_ppr_verdes.jpg", F + "kits_ppr_verde_01.jpg", F + "kits_ppr_verde_02.jpg", C + "acqua_system_ppr_fotos_obra.jpg"]
X["T09_7_Erros_Termofusao"] = [cover(8, "NÃO FAÇA", '7 erros que estragam<em>uma termofusão.</em>', "O nº 4 a gente vê em toda obra. Arrasta e confere a sua equipe <svg class=ic viewBox=\"0 0 24 24\"><path d=\"M4 12h15m-6-6 6 6-6 6\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2.6\" stroke-linecap=\"round\" stroke-linejoin=\"round\"/></svg>")]
for k, ((t, d), f) in enumerate(zip(ERROS, fotos9), 1):
    s = photo(f"{k + 1}/8", f, f"ERRO {k}", f"<svg class=\"x\" viewBox=\"0 0 24 24\"><circle cx=\"12\" cy=\"12\" r=\"12\" fill=\"#e23b3b\"/><path d=\"M8 8l8 8M16 8l-8 8\" stroke=\"#fff\" stroke-width=\"2.8\" stroke-linecap=\"round\"/></svg>{t}", d, h=560, size=64)
    if k == 7:
        s = P("navy", "8/8", f'<div class="frame" style="height:460px"><div style="background-image:url({img(f)})"></div></div>'
              f'<div class="txt" style="top:640px"><span class="tag">ERRO 7</span><h1 style="font-size:62px"><svg class=\"x\" viewBox=\"0 0 24 24\"><circle cx=\"12\" cy=\"12\" r=\"12\" fill=\"#e23b3b\"/><path d=\"M8 8l8 8M16 8l-8 8\" stroke=\"#fff\" stroke-width=\"2.8\" stroke-linecap=\"round\"/></svg>{t}</h1><p class="s">{d}</p>'
              '<p class="s" style="color:#ffc20e">Salva e manda pro seu instalador.</p><div class="wa" style="background:#ffc20e;color:#0d1f3c">WhatsApp (11) 99377-7793</div></div>')
    X["T09_7_Erros_Termofusao"].append(s)

# T10 — Sex 22/01 — Post "PPR com PERT: pode termofundir?"
X["T10_PPR_com_PERT"] = [P("blue", "1/1",
    '<div class="txt" style="top:190px"><span class="tag">DÚVIDA Nº 1 DE OBRA</span>'
    '<h1 style="font-size:72px">Pode termofundir PERT direto no PPR?</h1>'
    '<div class="big" style="font-size:250px;margin-top:20px">Não.</div>'
    '<h1 style="font-size:52px">São materiais diferentes.<em>A ligação é só com adaptador de transição.</em></h1>'
    + checks(["Uma ponta de termofusão (PPR)", "A outra de crimpagem ou anel deslizante (PERT)", "Sem rosca no meio"]) + '</div>')]

# ── Semana C: Gás ──────────────────────────────────────────────
# T12 — Ter 26/01 — Carrossel "Tripla segurança Sigas" (6)
X["T12_Tripla_Seguranca_Sigas"] = [
    cover(6, "GÁS · SIGAS TERMOFUSÃO", 'Seu tubo de gás tem seguro<em>de US$ 500 mil?</em>', "A tripla segurança do Sigas, camada por camada <svg class=ic viewBox=\"0 0 24 24\"><path d=\"M4 12h15m-6-6 6 6-6 6\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2.6\" stroke-linecap=\"round\" stroke-linejoin=\"round\"/></svg>", 86),
    photo("2/6", C + "sigas_termofusao_linha_produtos.jpg", "CAMADA 1", 'Aço galvanizado<em>de no mínimo 0,8 mm.</em>', "Por dentro: resistência mecânica de tubo metálico."),
    photo("3/6", C + "sigas_termofusao_fotos_instalacao.jpg", "CAMADA 2", 'Polietileno<em>de no mínimo 2,3 mm.</em>', "Por fora: não corrói e não conduz corrente elétrica."),
    text("4/6", "CAMADA 3", 'Termofusão:<em>vira uma peça só.</em>', '<p class="s">A conexão de soquete tem inserto metálico e vira uma peça só com o tubo. Também une por eletrofusão.</p>'
         '<div class="big" style="font-size:200px;margin-top:30px">260 °C</div>', top=230),
    text("5/6", "GARANTIA", '50 anos por escrito<em>+ seguro de US$ 500 mil.</em>', vs("Garantia", "50", "anos, por escrito", "Seguro RC", "US$ 500k", "de responsabilidade civil (US$ 500 mil)", "a"), top=230, size=66),
    text("6/6", "SALVA PRA APROVAÇÃO", 'Argumento pronto<em>pra levar à diretoria.</em>',
         checks(["Aço 0,8 mm + polietileno 2,3 mm + termofusão", "Até 1,5 bar · gás natural e GLP", "ABNT NBR 15526 e NBR 17247"]) + WA, theme="yellow", top=230, size=70),
]

# T13 — Qua 27/01 — Post "1,5 bar ou 5 bar?"
X["T13_Sigas_Termofusao_x_Flex"] = [P("navy", "1/1",
    '<div class="txt" style="top:180px"><span class="tag">ONDE USAR CADA UM</span>'
    '<h1 style="font-size:66px">Prumada ou ponto do fogão?<em>Cada um pede um tubo.</em></h1>'
    + vs("Termofusão", "1,5 bar", "20 a 110 mm · prumadas e ramais · termofusão ou eletrofusão",
         "Flex", "5 bar", "16 a 32 mm · do ramal até o ponto · montagem prensada", "both")
    + '<p class="s">Os dois se ligam direto, sem rosca, com adaptador.</p><p class="note">Salva essa. Fonte: manuais Sigas (Tecnofluidos).</p></div>')]

# T14 — Qui 28/01 — Carrossel "Sigas Flex: monte, corrija, só prense no final" (6)
X["T14_Sigas_Flex_Passo_a_Passo"] = [
    cover(6, "GÁS · SIGAS FLEX", 'Monte, corrija<em>e só prense no final.</em>', "Passo a passo, com o erro que estraga a vedação <svg class=ic viewBox=\"0 0 24 24\"><path d=\"M4 12h15m-6-6 6 6-6 6\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2.6\" stroke-linecap=\"round\" stroke-linejoin=\"round\"/></svg>"),
    photo("2/6", C + "sigas_flex_rolos.jpg", "PASSO 1", 'Cortar o tubo<em>no esquadro.</em>', "Corte reto, sem amassar a camada de alumínio."),
    photo("3/6", C + "sigas_flex_conexoes_fotos.jpg", "PASSO 2 · O ERRO MAIS COMUM", 'Chanfrar<em>sempre.</em>', "Sem chanfro, a borda do tubo danifica a vedação da conexão."),
    text("4/6", "PASSOS 3 E 4", 'Inserir até o batente<em>e prensar.</em>',
         '<div class="step">3</div><p class="s">Empurre até o batente da conexão de latão.</p><div class="step" style="margin-top:20px">4</div>'
         '<p class="s">Prense até os cabos da ferramenta ficarem paralelos.</p>', top=190),
    text("5/6", "RAIO MÍNIMO", 'Curvar sem<em>estrangular.</em>', table(["Tubo", "À mão", "Ferramenta"], [["16", "80 mm", "50 mm"], ["20", "100 mm", "60 mm"], ["26", "130 mm", "80 mm"], ["32", "160 mm", "100 mm"]]), top=200),
    text("6/6", "SALVA PRA EQUIPE", 'Dá pra montar tudo<em>e só prensar no fim.</em>',
         checks(["Fixar a cada 2 m", "Até 5 bar, de −20 a 60 °C", "Enterrado: use Sigas Termofusão"]) + WA, theme="yellow", top=230, size=70),
]

# T15 — Sex 29/01 — Post "Aprovado por quem fiscaliza"
X["T15_Sigas_Aprovado"] = [P("navy", "1/1",
    '<div class="txt" style="top:170px"><span class="tag">PROVA DE NORMA</span>'
    '<h1 style="font-size:68px">Bombeiros em 9 estados.<em>E as concessionárias de gás.</em></h1>'
    '<div class="chips">' + "".join(f"<span>{x}</span>" for x in ["SP", "PR", "MS", "AL", "RS", "SE", "PI", "RN", "ES"]) + '</div>'
    '<p class="s" style="margin-top:34px">Concessionárias:</p><div class="chips">'
    + "".join(f"<span>{x}</span>" for x in ["Comgás", "CEG", "CEGÁS", "Bahiagás", "Sulgás", "Compagás", "Copergás", "Algás", "Ultragaz"]) + '</div>'
    '<p class="s" style="margin-top:34px">Certificação ABNT e Bureau Veritas · NBR 15526 e NBR 17247.</p>'
    '<p class="note">Salva pra mostrar na próxima vistoria.</p></div>')]

# ── Semana D: Esgoto, Master Kit, ar-condicionado ──────────────
# T17 — Ter 02/02 — Carrossel "Duratop × PVC × ferro fundido" (7)
X["T17_Duratop_x_PVC_x_Ferro"] = [
    cover(7, "ESGOTO", 'O esgoto da cozinha recebe<em>óleo quente todo dia.</em>', "O PVC aguenta? Duratop × PVC × ferro fundido <svg class=ic viewBox=\"0 0 24 24\"><path d=\"M4 12h15m-6-6 6 6-6 6\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2.6\" stroke-linecap=\"round\" stroke-linejoin=\"round\"/></svg>", 84),
    photo("2/7", C + "duratop_linha_produtos.jpg", "1 · TEMPERATURA", 'Água quente e óleo<em>de fritura.</em>', "Duratop é polipropileno: aguenta o esgoto quente que castiga o PVC."),
    text("3/7", "2 · CORROSÃO", 'Não corrói.<em>Não conduz eletricidade.</em>', vs("Duratop", "0", "corrosão · mais leve e mais barato", "Ferro fundido", "corrói", "pesado e conduz eletricidade", "a"), top=230),
    text("4/7", "3 · JUNTA", 'Junta deslizante<em>sem cola.</em>', '<p class="s">Anel de vedação EN 681 (−57 a 107 °C). A posição da conexão ainda pode ser ajustada na montagem.</p>', top=300),
    text("5/7", "4 · FOGO E RUÍDO", 'Classe B2.<em>7 dB no XR.</em>', '<p class="s">Duratop XR: classe de fogo B2 (DIN 4102) e 7 dB com 1 litro por segundo, em ensaio do Fraunhofer IBP.</p>', top=300),
    text("6/7", "5 · RIGIDEZ", 'Até SN 32.<em>Pode ser enterrado.</em>', '<p class="s">O XR vai de 40 a 200 mm e pode ir enterrado.</p>', top=320),
    photo("7/7", C + "duratop_ralos_sifonicos.jpg", tag="BÔNUS · SIFONIX", h1='O telhado que drena<em>10× mais rápido.</em>', sub="Sistema sifônico: tubo cheio, coletor sem caimento e menos ralos. Salva pra próxima especificação.", size=58, crop=(0.5, 0.5, 0.85)),
]

# T18 — Qua 03/02 — Carrossel "Master Kit: quem monta é a MYB" (7)
X["T18_Master_Kit_MYB"] = [
    cover(7, "MASTER KIT", 'Pediu Master Kit pra Tecnofluidos?<em>Quem monta é a MYB.</em>', "A MYB é a montadora oficial dos kits Tecnofluidos <svg class=ic viewBox=\"0 0 24 24\"><path d=\"M4 12h15m-6-6 6 6-6 6\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2.6\" stroke-linecap=\"round\" stroke-linejoin=\"round\"/></svg>", 78),
    photo("2/7", F9 + "kit-chuveiro/kit_chuveiro_ppr_01_registros.jpg", "CHUVEIRO I E H", 'Kit chuveiro<em>em PPR ou PERT.</em>', "Com registros, na tipologia da sua obra."),
    photo("3/7", F9 + "kit-chuveiro/kit_chuveiro_ppr_02_misturador.jpg", "MONOCOMANDO", 'Kit chuveiro<em>monocomando.</em>', "Misturador montado, alinhado e testado."),
    photo("4/7", T + "fabrica_kits_chuveiro_e_manifolds.jpg", "ÁREA DE SERVIÇO", 'Kit área<em>de serviço.</em>', "Ponto do tanque e da máquina, prontos pra fixar."),
    photo("5/7", F + "2026-12-11/kit_chicote_flexivel_canopla_vaso.jpg", "CHICOTE", 'Kit chicote<em>banho e cozinha.</em>', "Ligações prontas até o ponto, no mesmo pedido do kit."),
    photo("6/7", T + "fabrica_kits_registros_estoque_01.jpg", "QUALIDADE", '100% testado.<em>Etiquetado por tipologia.</em>', "Cada kit sai conferido e identificado para a unidade."),
    text("7/7", "ORCE SEU MASTER KIT", 'Manda a tipologia<em>e a quantidade.</em>',
         checks(["Montadora oficial Tecnofluidos", "PPR ou PERT, de catálogo ou sob medida", "Levantamento do projeto pela engenharia MYB"]) + WA, theme="yellow", top=230, size=76),
]

# T19 — Qui 04/02 — Carrossel "Ar-condicionado sem cobre" (6)
X["T19_Ar_Condicionado_Sem_Cobre"] = [
    cover(6, "AR-CONDICIONADO", 'A tubulação do ar<em>não precisa mais ser de cobre.</em>', "Sigas Air Tec, em 5 números <svg class=ic viewBox=\"0 0 24 24\"><path d=\"M4 12h15m-6-6 6 6-6 6\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2.6\" stroke-linecap=\"round\" stroke-linejoin=\"round\"/></svg>", 84),
    text("2/6", "O QUE É", 'Multicamada<em>PE-RT · alumínio · PE-RT.</em>', '<p class="s">Tubo preto em rolos de 100 m, unido por prensagem (perfil TH). Norma ASTM F3346-19.</p>', top=300),
    text("3/6", "PRESSÃO E TEMPERATURA", 'Pressão de sobra,<em>de −40 a 95 °C.</em>', '<div class="big" style="font-size:230px;margin-top:20px">45 bar</div><p class="s">Trabalho a 40 bar, máximo de 45 bar.</p>', top=230),
    text("4/6", "GASES", 'Pronto pros gases<em>de hoje.</em>', '<div class="chips">' + "".join(f"<span>{x}</span>" for x in ["R410A", "R407A", "R32", "R22", "R134A"]) + '</div>', top=320),
    text("5/6", "SISTEMAS", 'Split, multi split<em>e VRF.</em>', checks(["Menos vazamento", "Menos vibração e ruído transmitidos", "Não conduz tensão elétrica induzida"]), top=280),
    text("6/6", "20 ANOS DE GARANTIA", 'Infra de ar por unidade,<em>sem cobre.</em>', '<p class="s">Sua obra já prevê a infraestrutura de ar-condicionado? Conta pra gente nos comentários.</p>' + WA, theme="yellow", top=280, size=76),
]

# T20 — Sex 05/02 — Post "Tubo-guia"
X["T20_Tubo_Guia"] = [P("blue", "1/1",
    f'<div class="frame" style="height:560px"><div style="background-image:url({img(T + "fabrica_kits_chuveiro_e_manifolds.jpg")})"></div></div>'
    '<div class="txt" style="top:740px"><span class="tag">VOCÊ SABIA?</span>'
    '<h1 style="font-size:64px">Dá pra trocar o tubo<em>sem quebrar a parede.</em></h1>'
    '<p class="s">Com o PERT dentro do tubo-guia, do manifold até o ponto, o tubo velho sai e o novo entra pelo mesmo caminho. Sem quebra, sem azulejo novo.</p></div>')]

if __name__ == "__main__":
    g.PIECES = X
    g.render(sys.argv[1])
