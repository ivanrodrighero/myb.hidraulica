"""Feed de janeiro, semana 1 (05 a 10/01/2027). Uso: python3 jan_sem1.py <saida>"""
import sys
import gen_feed as g
from gen_feed import page, img, checks, F

F9 = F + "2026-12-09/"
P = {}

# J1 — Ter 05/01 — Carrossel "3 sinais" (formato 'Why you should stop')
P["J1_3_Sinais_de_Atraso"] = [
    page("yellow", "1/5", '<div class="txt" style="top:280px"><span class="tag">OBRA 2027</span><h1 style="font-size:92px">3 sinais de que a hidráulica<em>vai atrasar a sua obra.</em></h1>'
         '<p class="s" style="font-size:40px">Se você reconhecer um deles em janeiro, ainda dá tempo de corrigir. Arrasta 👉</p></div>'),
    page("navy", "2/5", f'<div class="frame" style="height:620px"><div style="background-image:url({img(F + "kits_registros_estoque_02.jpg")})"></div></div>'
         '<div class="txt" style="top:810px"><span class="tag">SINAL 1</span><h1 style="font-size:60px">O material chega picado, por pedido de emergência.</h1>'
         '<p class="s">Compra sem planejamento por pavimento vira falta de peça e equipe parada.</p></div>'),
    page("navy", "3/5", f'<div class="frame" style="height:620px"><div style="background-image:url({img(F + "linha_montagem_vista_aerea.jpg")})"></div></div>'
         '<div class="txt" style="top:810px"><span class="tag">SINAL 2</span><h1 style="font-size:60px">Cada unidade é montada de um jeito, no canteiro.</h1>'
         '<p class="s">Sem padrão, o teste de estanqueidade vira loteria e o retrabalho aparece no fim.</p></div>'),
    page("navy", "4/5", f'<div class="frame" style="height:620px"><div style="background-image:url({img(F + "kit_instalado_obra_laser.jpg")})"></div></div>'
         '<div class="txt" style="top:810px"><span class="tag">SINAL 3</span><h1 style="font-size:60px">Ninguém compatibilizou a hidráulica com o drywall.</h1>'
         '<p class="s">Kit sem suporte adequado e shaft decidido na hora geram quebra e atraso.</p></div>'),
    page("yellow", "5/5", '<div class="txt" style="top:300px"><span class="tag">COMO EVITAR</span><h1 style="font-size:80px">Kit pronto, testado<em>e identificado.</em></h1>'
         + checks(["Levantamento do projeto feito pela MYB", "Kit montado e testado na fábrica", "Estrutura, kit e material num fornecedor só"])
         + '<div class="wa">WhatsApp (11) 99377-7793</div></div>'),
]

# J2 — Qua 06/01 — "Um estudo que a gente acabou de inventar" (trend 'A Study I Just Made Up')
P["J2_Estudo_Inventado"] = [page("blue", "1/1",
    '<div class="txt" style="top:180px"><span class="tag">ESTUDO QUE A GENTE ACABOU DE INVENTAR*</span>'
    '<div class="big" style="font-size:230px">100%</div>'
    '<h1 style="font-size:64px">dos engenheiros que receberam o kit pronto<em>dormiram melhor na véspera da vistoria.</em></h1>'
    '<p class="s" style="font-size:30px;margin-top:40px;opacity:.85">*Inventado mesmo 😄. O dado real: −17% no custo do shaft num estudo comparativo de 450 unidades. Resultado varia conforme o projeto.</p></div>')]

# J4 — Sex 08/01 — humor ('Quando o gestor pergunta X e você já fez Y')
P["J4_Humor_Ja_Chegou"] = [page("navy", "1/1",
    f'<div class="frame" style="height:600px"><div style="background-image:url({img(F + "kits_pex_vermelho_estoque.jpg")})"></div></div>'
    '<div class="txt" style="top:790px"><span class="tag">SEXTOU NA OBRA</span>'
    '<h1 style="font-size:58px">Quando o gerente pergunta se a hidráulica do pavimento já foi montada…<em>e o kit já chegou testado da fábrica. 😎</em></h1></div>')]

# J5 — Sáb 09/01 — produto: kit chuveiro PPR
P["J5_Kit_Chuveiro_PPR"] = [page("blue", "1/1",
    f'<div class="frame" style="height:580px"><div style="background-image:url({img(F9 + "kit-chuveiro/kit_chuveiro_ppr_02_misturador.jpg", (0.5, 0.45, 0.95))})"></div></div>'
    '<div class="txt" style="top:760px"><span class="tag">PRODUTO EM FOCO</span><h1>Kit chuveiro PPR<em>pronto pra instalar.</em></h1>'
    + checks(["Montado e testado na fábrica", "Na medida do projeto, unidade por unidade", "Também em PERT, para drywall ou alvenaria"]) + '</div>')]

# J6 — Dom 10/01 — 'Isso ou aquilo?' (interativo)
def tot(n, a, b, foto, crop=None):
    return page("navy", f"{n}/5", f'<div class="frame" style="height:640px"><div style="background-image:url({img(foto, crop)})"></div></div>'
                f'<div class="txt" style="top:830px"><span class="tag">ISSO OU AQUILO? {n - 1}</span><h1 style="font-size:66px">{a}<em>ou {b}?</em></h1>'
                '<p class="s">Comenta a sua escolha 👇</p></div>')
P["J6_Isso_ou_Aquilo"] = [
    page("yellow", "1/5", '<div class="txt" style="top:330px"><span class="tag">DOMINGO INTERATIVO</span><h1 style="font-size:110px">Isso ou<em>aquilo?</em></h1>'
         '<p class="s" style="font-size:42px">3 escolhas que todo engenheiro faz na obra. Responde nos comentários: 1A, 2B, 3A… 👇</p></div>'),
    tot(2, "PPR", "PERT", F + "kits_ppr_verde_01.jpg"),
    tot(3, "Shaft de alvenaria", "estrutura metálica", "midia/2026-12/sw_4.jpg", (0.5, 0.33, 0.9)),
    tot(4, "Montar no canteiro", "receber o kit pronto", F + "kits_registros_estoque_01.jpg"),
    page("yellow", "5/5", '<div class="txt" style="top:330px"><span class="tag">A GENTE AJUDA A DECIDIR</span><h1 style="font-size:80px">Cada obra pede<em>uma resposta.</em></h1>'
         '<p class="s">Manda o projeto: a engenharia da MYB faz o levantamento e indica o sistema.</p><div class="wa">WhatsApp (11) 99377-7793</div></div>'),
]

if __name__ == "__main__":
    g.PIECES = P
    g.render(sys.argv[1])
