import sys
from gen_reel import build

V = "midia/acervo-fabrica/videos/"
SC = [
    dict(dur=2.6, video=V + "2026-11-24_montagem_kit_pex_bancada.mp4", ss=3,
         html='<div class="top"><span class="tag">BASTIDORES MYB</span><h1>Um kit hidráulico<em>do começo ao fim.</em></h1><p>Em 15 segundos ⏱️</p></div>'),
    dict(dur=3.4, video=V + "2026-11-24_montagem_kit_pex_bancada.mp4", ss=20,
         html='<div class="bot"><span class="tag">1</span><h1>Montagem<em>na bancada.</em></h1></div>'),
    dict(dur=3.0, video=V + "2026-11-27_montagem_kit_ppr_quadro.mp4", ss=2,
         html='<div class="bot"><span class="tag">2</span><h1>Fixado no<em>quadro metálico.</em></h1></div>'),
    dict(dur=3.0, video=V + "2026-11-27_kit_ppr_pronto.mp4", ss=4,
         html='<div class="bot"><span class="tag">3</span><h1>Pronto<em>e conferido.</em></h1></div>'),
    dict(dur=2.6, photo="midia/acervo-fabrica/fotos/carga_caminhao_kits_azuis_placa_borrada.jpg",
         html='<div class="bot"><span class="tag">4</span><h1>Direto<em>pra obra.</em></h1></div>'),
    dict(dur=3.2, html='<div class="top c" style="top:640px"><h1>Manda o projeto<em>da sua obra.</em></h1><div class="wa">(11) 98820-0543</div>'
                       '<p style="margin-top:40px">@myb.hidraulica</p></div>'),
]
build(SC, sys.argv[1])
