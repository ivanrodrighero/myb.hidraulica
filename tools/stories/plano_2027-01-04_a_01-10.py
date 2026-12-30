# Stories MYB 04/01 a 10/01/2027 (S97–S117). Volta do atendimento; ritmo semanal normal.
F = "midia/acervo-fabrica/fotos/"
F9, F10 = F + "2026-12-09/", F + "2026-12-10/"
WA = "https://wa.me/5511993777793"
N = lambda t: dict(sched="notif", text=f"STICKER: {t} — cole na área iluminada antes de publicar")

_raw = [
 # 04/01 seg — Reel Desenho ao real (manual)
 ("2027-01-04", "07:30", dict(kind="photo", photo=F + "linha_montagem_vista_aerea.jpg", label="Voltamos!", title="Bancada ligada.\nAtendimento aberto.", sub="Bom 2027 de obras")),
 ("2027-01-04", "12:15", dict(kind="teaser", label="Hoje no feed", title="Do desenho ao real", sub="Você manda o projeto. A gente entrega a peça pronta.")),
 ("2027-01-04", "18:30", dict(kind="poll", label="Enquete", title="Sua obra começa 2027 em qual fase?", **N("Enquete 'Fundação/estrutura' / 'Instalações'"))),
 # 05/01 ter — Carrossel 3 sinais
 ("2027-01-05", "07:30", dict(kind="question", label="Você sabia?", title="Dá pra saber em janeiro se a hidráulica vai atrasar?", sub="3 sinais no feed de hoje")),
 ("2027-01-05", "12:15", dict(kind="teaser", label="Hoje no feed", title="3 sinais de que a hidráulica vai atrasar a sua obra", sub="Arrasta e confere")),
 ("2027-01-05", "18:30", dict(kind="quiz", label="Quiz", title="Qual destes NÃO é sinal de atraso?", **N("Teste (quiz) — A) Material picado  B) Kit testado na fábrica  C) Cada unidade de um jeito — certa: B"))),
 # 06/01 qua — Estudo inventado
 ("2027-01-06", "07:30", dict(kind="big", label="Estudo inventado*", title="100% dos engenheiros com kit pronto dormem melhor.", sub="*Inventado. O real está no feed 😄")),
 ("2027-01-06", "12:15", dict(kind="stat", label="O dado real", num="−17%", line="no custo do shaft", sub="estudo comparativo de 450 unidades · varia conforme o projeto")),
 ("2027-01-06", "18:30", dict(kind="cta", label="Calcule a sua obra", title="Manda o projeto que a gente calcula", link=WA)),
 # 07/01 qui — Reel kit do começo ao fim
 ("2027-01-07", "07:30", dict(kind="teaser", label="Reel novo", title="Da bancada direto pra obra em 30 segundos", hint="toque no perfil e assista ↑")),
 ("2027-01-07", "12:15", dict(kind="photo", photo=F + "kits_registros_estoque_01.jpg", label="Bastidores", title="Cada kit sai conferido.", sub="Montado e testado antes de ir pro caminhão")),
 ("2027-01-07", "18:30", dict(kind="ask", label="Caixa de perguntas", title="O que você quer ver da fábrica por dentro?", **N("Caixa de perguntas 'Mostra aí'"))),
 # 08/01 sex — humor
 ("2027-01-08", "07:30", dict(kind="big", label="Sextou na obra", title="“A hidráulica do pavimento já tá montada?”", xl=False)),
 ("2027-01-08", "12:15", dict(kind="big", label="Sextou na obra", title="Já chegou testada da fábrica. 😎", xl=True)),
 ("2027-01-08", "18:30", dict(kind="cta", label="Bom fim de semana!", title="Segunda tem mais fábrica", link=WA)),
 # 09/01 sáb — kit chuveiro PPR
 ("2027-01-09", "07:30", dict(kind="photo", photo=F9 + "kit-chuveiro/kit_chuveiro_ppr_03_misturador.jpg", label="Produto em foco", title="Kit chuveiro PPR", sub="Pronto pra instalar")),
 ("2027-01-09", "12:15", dict(kind="versus", label="Kit chuveiro", title="PPR ou PERT? A MYB monta nos dois.",
                              left=["PPR", "Termofusão", "Tubo rígido"], right=["PERT", "Crimpagem ou anel", "Tubo flexível"])),
 ("2027-01-09", "18:30", dict(kind="big", label="Bom sábado", title="Drywall ou alvenaria: o kit vem pro seu sistema.")),
 # 10/01 dom — Isso ou aquilo
 ("2027-01-10", "07:30", dict(kind="big", label="Domingo interativo", title="Isso ou aquilo?", sub="3 escolhas no feed às 10h", xl=True)),
 ("2027-01-10", "12:15", dict(kind="teaser", label="Hoje no feed", title="PPR ou PERT? Alvenaria ou metálica?", sub="Comenta a sua escolha")),
 ("2027-01-10", "18:30", dict(kind="cta", label="Semana que vem", title="Mande o projeto e comece a semana na frente", link=WA)),
]

STORIES = []
for n, (d, t, s) in enumerate(_raw, start=97):
    s.update(id=f"S{n:03d}" if n > 99 else f"S{n:02d}", date=d, time=t)
    s.setdefault("sched", "auto")
    STORIES.append(s)
