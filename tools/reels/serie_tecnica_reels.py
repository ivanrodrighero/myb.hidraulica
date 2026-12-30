"""Os 4 Reels da Série Técnica (11/01, 18/01, 25/01, 01/02/2027). Uso: python3 serie_tecnica_reels.py <pasta_saida>
Cada Reel termina com 0,9 s de capa (o agendamento usa thumbnailOffset = duração − 300 ms).
"""
import os, sys
from gen_reel import build

T = "midia/acervo-fabrica/fotos/2026-11-24-tratadas/"
C = "midia/catalogos/myb/"
OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)
TG = '<div style="position:absolute;inset:0;background:linear-gradient(rgba(13,31,60,.95) 0%,rgba(13,31,60,.8) 30%,rgba(13,31,60,0) 52%)"></div>'
BG = '<div style="position:absolute;inset:0;background:linear-gradient(rgba(13,31,60,0) 45%,rgba(13,31,60,.85) 68%,rgba(13,31,60,.95) 100%)"></div>'
MG = '<div style="position:absolute;inset:0;background:rgba(13,31,60,.55)"></div>'
CTA = ('<div class="top c" style="top:600px"><h1>Manda o projeto<em>da sua obra.</em></h1><div class="wa">(11) 99377-7793</div>'
       '<p style="margin-top:40px">@myb.hidraulica</p></div>')


def capa(tag, a, b, foto):
    return dict(dur=0.9, photo=foto, html=BG + f'<div class="bot" style="bottom:300px"><span class="tag" style="font-size:44px">{tag}</span>'
                f'<h1 style="font-size:118px">{a}<em>{b}</em></h1><p>assista <svg viewBox="0 0 24 24" style="width:.8em;height:.8em;vertical-align:-0.05em"><path d="M7 4l13 8-13 8z" fill="#ffc20e"/></svg></p></div>')


def num(tag, big, line, sub=""):
    return (f'<div class="top c" style="top:520px"><span class="tag">{tag}</span>'
            f'<h1 style="font-size:230px;color:#ffc20e">{big}</h1><h1 style="font-size:76px">{line}</h1>'
            + (f'<p>{sub}</p>' if sub else "") + '</div>')


REELS = {
    "MYB_T01_Reel_PERT_ou_PEX": [
        dict(dur=3.0, photo=T + "carga_van_kits_chuveiro_pert.jpg",
             html=TG + '<div class="top"><span class="tag">PERT OU PEX?</span><h1>Os dois são flexíveis.<em>Só um tem 50 anos de garantia.</em></h1></div>'),
        dict(dur=2.6, html=num("1 · GARANTIA", "50 × 30", "anos: PERT × PEX", "O PERT ainda tem apólice de seguro")),
        dict(dur=2.6, photo=T + "kit_chuveiro_pert_estrutura_galvanizada.jpg",
             html=BG + '<div class="bot"><span class="tag">2 · OPACO</span><h1>Menos de 0,2%<em>da luz passa.</em></h1><p>Sem luz, sem alga dentro do tubo.</p></div>'),
        dict(dur=2.4, html=num("3 · CURVA", "5× × 6×", "o diâmetro de raio mínimo", "O PERT dobra mais fechado")),
        dict(dur=2.4, html=num("4 · ALONGAMENTO", "780%", "× 400% antes de romper")),
        dict(dur=2.4, photo=T + "fabrica_kits_chuveiro_e_manifolds.jpg",
             html=BG + '<div class="bot"><span class="tag">5 · COR</span><h1>Azul é fria.<em>Vermelho é quente.</em></h1><p>E o PERT é reciclável.</p></div>'),
        dict(dur=3.0, html=CTA),
        capa("PERT OU PEX?", "Só um tem", "50 anos de garantia.", T + "carga_van_kits_chuveiro_pert.jpg"),
    ],
    "MYB_T06_Reel_5_Segundos": [
        dict(dur=2.6, photo=C + "fabrica_kits_ppr_verdes.jpg",
             html=TG + '<div class="top"><span class="tag">TERMOFUSÃO PPR</span><h1>5 segundos<em>e virou uma peça só.</em></h1><p>Conta comigo.</p></div>'),
        *[dict(dur=1.0, photo=C + "acqua_system_ppr_linha_produtos.jpg",
               html=MG + f'<div class="top c" style="top:640px"><h1 style="font-size:420px;color:#ffc20e">{n}</h1><p>tubo de 20 mm a 260 °C</p></div>') for n in (5, 4, 3, 2, 1)],
        dict(dur=2.8, photo=C + "acqua_system_ppr_fotos_obra.jpg",
             html=BG + '<div class="bot"><span class="tag">PRONTO</span><h1>Tubo e conexão<em>viraram um só.</em></h1><p>Sem rosca, sem cola, sem solda.</p></div>'),
        dict(dur=2.6, html=num("NO BRASIL HÁ", "+30 anos", "de termofusão", "Abaixo de 10 °C, aquece 50% a mais")),
        dict(dur=3.0, html=CTA),
        capa("TERMOFUSÃO PPR", "5 segundos", "e virou uma peça só.", C + "fabrica_kits_ppr_verdes.jpg"),
    ],
    "MYB_T11_Reel_Sigas_x_Cobre": [
        dict(dur=3.0, photo=C + "sigas_termofusao_fotos_instalacao.jpg",
             html=TG + '<div class="top"><span class="tag">GÁS · SIGAS × COBRE</span><h1>Num prédio de 20 andares,<em>isso foi 3× mais rápido.</em></h1></div>'),
        dict(dur=2.6, html=num("TÊ DE 2 POLEGADAS", "3×", "mais rápido que o cobre")),
        dict(dur=2.6, photo=C + "sigas_termofusao_linha_produtos.jpg",
             html=BG + '<div class="bot"><span class="tag">POR DENTRO</span><h1>Aço galvanizado<em>+ polietileno.</em></h1><p>Unido por termofusão a 260 °C.</p></div>'),
        dict(dur=2.6, html=num("NA OBRA", "0", "solda · selante · sucata", "Sem valor de sucata: ninguém furta da obra")),
        dict(dur=2.6, html=num("GARANTIA", "50 anos", "+ seguro de US$ 500 mil")),
        dict(dur=3.0, html=CTA),
        capa("GÁS · SIGAS × COBRE", "3× mais rápido", "que o cobre.", C + "sigas_termofusao_fotos_instalacao.jpg"),
    ],
    "MYB_T16_Reel_Esgoto_7dB": [
        dict(dur=3.0, photo=C + "duratop_linha_produtos.jpg",
             html=TG + '<div class="top"><span class="tag">ESGOTO SILENCIOSO</span><h1>Esse é o som do esgoto<em>do apartamento de cima.</em></h1></div>'),
        dict(dur=2.8, html=num("DURATOP XR", "7 dB", "com 1 litro por segundo", "Ensaio do Fraunhofer IBP, na Alemanha")),
        dict(dur=2.6, photo=C + "duratop_ralos_sifonicos.jpg",
             html=BG + '<div class="bot"><span class="tag">AGUENTA</span><h1>Água quente<em>e óleo de fritura.</em></h1><p>Polipropileno, junta sem cola.</p></div>'),
        dict(dur=2.6, html=num("E MAIS", "B2", "classe de fogo", "Rigidez até SN 32 · pode ser enterrado")),
        dict(dur=3.0, html=CTA),
        capa("ESGOTO SILENCIOSO", "7 dB:", "o esgoto que não se ouve.", C + "duratop_linha_produtos.jpg"),
    ],
}

for name, sc in REELS.items():
    build(sc, os.path.join(OUT, name + ".mp4"))
