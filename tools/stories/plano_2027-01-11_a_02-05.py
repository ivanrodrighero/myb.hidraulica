# Stories MYB 11/01 a 05/02/2027 (S118–S195). Acompanha a Série Técnica (feed às 17h30, seg–sex).
# Regra de copy: 7h30 = curiosidade que prende ("você sabia?"); 12h15 = número ou imagem ligado ao post do dia;
# 18h30 = interação (quiz/enquete/caixa por lembrete) ou link do WhatsApp. Fim de semana: bastidores + curiosidade + quiz.
F = "midia/acervo-fabrica/fotos/"
T = F + "2026-11-24-tratadas/"
F9, F10 = F + "2026-12-09/", F + "2026-12-10/"
C = "midia/catalogos/myb/"
WA = "https://wa.me/5511993777793"
N = lambda t: dict(sched="notif", text=f"STICKER: {t} — cole na área iluminada antes de publicar")

_raw = [
 # ── Semana A: PERT ─────────────────────────────────────────────
 # 11/01 seg — Reel PERT ou PEX?
 ("2027-01-11", "07:30", dict(kind="question", label="Você sabia?", title="PERT e PEX parecem iguais. A garantia não é.", sub="Hoje às 17h30 no feed")),
 ("2027-01-11", "12:15", dict(kind="stat", label="Garantia de fábrica", num="50 × 30", line="anos: PERT × PEX", sub="PERT com apólice de seguro · manual Tecnofluidos")),
 ("2027-01-11", "18:30", dict(kind="poll", label="Enquete", title="Na sua obra, o tubo flexível é PERT ou PEX?", **N("Enquete 'PERT' / 'PEX'"))),
 # 12/01 ter — Carrossel PERT × PEX
 ("2027-01-12", "07:30", dict(kind="big", label="Curiosidade", title="O PERT não é reticulado. Por isso dobra mais fechado.")),
 ("2027-01-12", "12:15", dict(kind="versus", label="Lado a lado", title="PERT × PEX",
                              left=["PERT", "50 anos + seguro", "Curva 5× o Ø", "Estica 780%"], right=["PEX", "30 anos", "Curva 6× o Ø", "Estica 400%"])),
 ("2027-01-12", "18:30", dict(kind="quiz", label="Quiz", title="Qual tubo tem 50 anos de garantia com seguro?", **N("Teste (quiz) — A) PEX  B) PERT — certa: B"))),
 # 13/01 qua — < 0,2%
 ("2027-01-13", "07:30", dict(kind="question", label="Você sabia?", title="Tubo transparente pode criar alga por dentro.", sub="O PERT resolveu com a cor")),
 ("2027-01-13", "12:15", dict(kind="stat", label="Luz que atravessa o PERT", num="< 0,2%", line="azul e vermelho", sub="sem luz, sem alga dentro do tubo")),
 ("2027-01-13", "18:30", dict(kind="ask", label="Caixa de perguntas", title="Qual dúvida de tubo você nunca teve coragem de perguntar?", **N("Caixa de perguntas 'Pergunta pro engenheiro'"))),
 # 14/01 qui — Crimpagem
 ("2027-01-14", "07:30", dict(kind="photo", photo=T + "kit_chuveiro_pert_estrutura_galvanizada.jpg", label="Detalhe que ninguém vê", title="Tem um anel plástico dentro da abraçadeira.", sub="Ele protege o tubo na crimpagem")),
 ("2027-01-14", "12:15", dict(kind="teaser", label="Hoje no feed", title="Crimpagem PERT em 5 passos", sub="Salva e manda pra equipe")),
 ("2027-01-14", "18:30", dict(kind="quiz", label="Quiz", title="Pra que serve o anel plástico da crimpagem?", **N("Teste (quiz) — A) Acabamento  B) Proteger o tubo do metal — certa: B"))),
 # 15/01 sex — Quanto o PERT aguenta
 ("2027-01-15", "07:30", dict(kind="big", label="Teste de laboratório", title="1 ano inteiro a 110 °C, sob pressão. O PERT passou.")),
 ("2027-01-15", "12:15", dict(kind="stat", label="Pressão de trabalho PERT", num="10 / 6 bar", line="fria / quente a 70 °C", sub="50 anos · fator de segurança 1,5")),
 ("2027-01-15", "18:30", dict(kind="cta", label="Bom fim de semana!", title="Manda o projeto: a gente especifica o tubo certo", link=WA)),
 # 16/01 sáb
 ("2027-01-16", "07:30", dict(kind="photo", photo=T + "fabrica_kits_chuveiro_e_manifolds.jpg", label="Sábado na fábrica", title="Manifold de latão + kits PERT", sub="Prontos pra sair")),
 ("2027-01-16", "12:15", dict(kind="big", label="Curiosidade", title="Com manifold, cada ponto tem o seu tubo. Zero conexão no meio da parede.")),
 ("2027-01-16", "18:30", dict(kind="quiz", label="Quiz de sábado", title="Ponto a ponto com manifold tem quantas conexões dentro da parede?", **N("Teste (quiz) — A) Várias  B) Nenhuma — certa: B"))),
 # 17/01 dom
 ("2027-01-17", "07:30", dict(kind="photo", photo=C + "kits_chuveiro_personalizados_render.jpg", label="Catálogo MYB", title="Kit chuveiro: 20 modelos de catálogo", sub="CH001 a CH020 · ou sob medida")),
 ("2027-01-17", "12:15", dict(kind="big", label="Domingo", title="Semana que vem: a termofusão em números. 🔥")),
 ("2027-01-17", "18:30", dict(kind="cta", label="Começa a semana na frente", title="Manda o projeto hoje, recebe o levantamento na semana", link=WA)),
 # ── Semana B: Termofusão / PPR ─────────────────────────────────
 # 18/01 seg — Reel 5 segundos
 ("2027-01-18", "07:30", dict(kind="stat", label="Temperatura da termofusão", num="260 °C", line="tubo e conexão viram um só", sub="sem rosca, sem cola, sem solda")),
 ("2027-01-18", "12:15", dict(kind="teaser", label="Reel às 17h30", title="5 segundos e virou uma peça só", sub="Assiste com som")),
 ("2027-01-18", "18:30", dict(kind="poll", label="Enquete", title="Na sua obra: termofusão ou rosca?", **N("Enquete 'Termofusão' / 'Rosca'"))),
 # 19/01 ter — Tabela
 ("2027-01-19", "07:30", dict(kind="question", label="Você sabia?", title="No frio, a termofusão precisa de 50% mais tempo.", sub="Abaixo de 10 °C")),
 ("2027-01-19", "12:15", dict(kind="versus", label="Tempo de aquecimento", title="Termofusão PPR (260 °C)",
                              left=["Ø 20 mm", "5 s"], right=["Ø 110 mm", "50 s"])),
 ("2027-01-19", "18:30", dict(kind="quiz", label="Quiz", title="Quanto tempo aquece um tubo de 20 mm?", **N("Teste (quiz) — A) 5 s  B) 30 s — certa: A"))),
 # 20/01 qua — A cor da linha
 ("2027-01-20", "07:30", dict(kind="photo", photo=T + "fabrica_kits_ppr_verde.jpg", label="Olha a linha do tubo", title="Ela diz se aguenta água quente.", sub="Hoje às 17h30 no feed")),
 ("2027-01-20", "12:15", dict(kind="versus", label="Linhas do PPR", title="A cor diz a pressão",
                              left=["Linha azul", "PN12", "Só fria"], right=["Linha vermelha", "PN20 / PN25", "Quente e fria"])),
 ("2027-01-20", "18:30", dict(kind="quiz", label="Quiz", title="Linha azul no tubo PPR significa…", **N("Teste (quiz) — A) Só água fria  B) Água quente — certa: A"))),
 # 21/01 qui — 7 erros
 ("2027-01-21", "07:30", dict(kind="big", label="Erro nº 4", title="Maçarico não substitui soprador. Nunca.")),
 ("2027-01-21", "12:15", dict(kind="teaser", label="Hoje no feed", title="7 erros que estragam uma termofusão", sub="O nº 4 a gente vê em toda obra")),
 ("2027-01-21", "18:30", dict(kind="ask", label="Caixa de perguntas", title="Qual o erro de instalação mais absurdo que você já viu?", **N("Caixa de perguntas 'Conta aí'"))),
 # 22/01 sex — PPR com PERT
 ("2027-01-22", "07:30", dict(kind="question", label="Dúvida nº 1 de obra", title="Pode termofundir PERT no PPR?", sub="Resposta às 17h30")),
 ("2027-01-22", "12:15", dict(kind="big", label="Resposta", title="Não. Só com adaptador de transição. 🔁")),
 ("2027-01-22", "18:30", dict(kind="cta", label="Bom fim de semana!", title="Dúvida de especificação? Fala com a engenharia", link=WA)),
 # 23/01 sáb
 ("2027-01-23", "07:30", dict(kind="photo", photo=F9 + "parede-hidraulica/parede_hidraulica_04_frente.jpg", label="Sábado na fábrica", title="Parede hidráulica montada", sub="Chega pronta pro drywall")),
 ("2027-01-23", "12:15", dict(kind="stat", label="Capacidade da fábrica", num="20 mil", line="kits por mês", sub="montados e testados em Cajamar")),
 ("2027-01-23", "18:30", dict(kind="quiz", label="Quiz de sábado", title="O PPR está no Brasil há mais de…", **N("Teste (quiz) — A) 10 anos  B) 30 anos — certa: B"))),
 # 24/01 dom
 ("2027-01-24", "07:30", dict(kind="photo", photo=F9 + "parede-hidraulica/parede_hidraulica_05_travessas.jpg", label="Catálogo MYB", title="Travessas por ponto: vaso, ducha, lavatório", sub="TR001 a TR009 · PPR ou PERT")),
 ("2027-01-24", "12:15", dict(kind="big", label="Domingo", title="Semana que vem: gás. E por que o cobre está saindo das obras. 🔥")),
 ("2027-01-24", "18:30", dict(kind="cta", label="Começa a semana na frente", title="Manda o projeto de gás pra gente levantar", link=WA)),
 # ── Semana C: Gás ──────────────────────────────────────────────
 # 25/01 seg — Sigas × cobre (aniversário de SP)
 ("2027-01-25", "07:30", dict(kind="big", label="Parabéns, São Paulo! 🏙️", title="473 anos de cidade. Muitos prédios com a nossa hidráulica.")),
 ("2027-01-25", "12:15", dict(kind="stat", label="Sigas × cobre", num="3×", line="mais rápido", sub="tê de 2\" num prédio de 20 andares")),
 ("2027-01-25", "18:30", dict(kind="poll", label="Enquete", title="Sua obra ainda faz gás em cobre?", **N("Enquete 'Ainda cobre' / 'Já mudamos'"))),
 # 26/01 ter — Tripla segurança
 ("2027-01-26", "07:30", dict(kind="question", label="Você sabia?", title="Esse tubo de gás tem aço por dentro.", sub="Tripla segurança no feed")),
 ("2027-01-26", "12:15", dict(kind="photo", photo=C + "sigas_termofusao_linha_produtos.jpg", label="Sigas Termofusão", title="Aço 0,8 mm + PE 2,3 mm + termofusão", sub="50 anos de garantia")),
 ("2027-01-26", "18:30", dict(kind="quiz", label="Quiz", title="Seguro de responsabilidade civil do Sigas:", **N("Teste (quiz) — A) US$ 50 mil  B) US$ 500 mil — certa: B"))),
 # 27/01 qua — 1,5 × 5 bar
 ("2027-01-27", "07:30", dict(kind="big", label="Curiosidade", title="Sigas não tem valor de sucata. Ninguém furta da obra.")),
 ("2027-01-27", "12:15", dict(kind="versus", label="Onde usar cada um", title="Termofusão × Flex",
                              left=["Termofusão", "20–110 mm", "Prumada e ramal", "1,5 bar"], right=["Flex", "16–32 mm", "Até o ponto", "5 bar"])),
 ("2027-01-27", "18:30", dict(kind="poll", label="Enquete", title="Sua próxima obra: gás natural ou GLP?", **N("Enquete 'Gás natural' / 'GLP'"))),
 # 28/01 qui — Sigas Flex
 ("2027-01-28", "07:30", dict(kind="photo", photo=C + "sigas_flex_rolos.jpg", label="Sigas Flex", title="Monta, corrige e só prensa no final.", sub="Passo a passo às 17h30")),
 ("2027-01-28", "12:15", dict(kind="big", label="Erro que estraga a vedação", title="Cortou o tubo? Chanfra antes de encaixar.")),
 ("2027-01-28", "18:30", dict(kind="ask", label="Caixa de perguntas", title="Dúvida sobre gás? Manda que o engenheiro responde", **N("Caixa de perguntas 'Dúvida de gás'"))),
 # 29/01 sex — Aprovado por quem fiscaliza
 ("2027-01-29", "07:30", dict(kind="stat", label="Sigas aprovado", num="9 estados", line="nos Corpos de Bombeiros", sub="+ Comgás e mais 8 concessionárias")),
 ("2027-01-29", "12:15", dict(kind="photo", photo=C + "sigas_termofusao_fotos_instalacao.jpg", label="Na obra", title="Prumada e medidores em Sigas", sub="ABNT NBR 15526 e 17247")),
 ("2027-01-29", "18:30", dict(kind="cta", label="Bom fim de semana!", title="Projeto de gás? A MYB levanta e fornece", link=WA)),
 # 30/01 sáb
 ("2027-01-30", "07:30", dict(kind="photo", photo=T + "carga_caminhao_estruturas_steel.jpg", label="Sábado de expedição", title="Estruturas TH Steel saindo", sub="Direto pra obra")),
 ("2027-01-30", "12:15", dict(kind="big", label="Curiosidade", title="O Shaft Modular Bipartido tem pedido de patente no INPI.")),
 ("2027-01-30", "18:30", dict(kind="quiz", label="Quiz de sábado", title="O shaft da MYB vem em quantos módulos?", **N("Teste (quiz) — A) 1  B) 2 — certa: B"))),
 # 31/01 dom
 ("2027-01-31", "07:30", dict(kind="photo", photo=C + "nossas_obras_colagem.jpg", label="Nossas obras", title="Cyrela, Even, Vitacon, Tishman Speyer…", sub="Obrigado por construir com a MYB")),
 ("2027-01-31", "12:15", dict(kind="big", label="Domingo", title="Semana que vem: esgoto silencioso e ar-condicionado sem cobre. 🤫")),
 ("2027-01-31", "18:30", dict(kind="cta", label="Fevereiro começa amanhã", title="Manda o projeto e feche o mês com proposta", link=WA)),
 # ── Semana D: Esgoto, Master Kit, ar-condicionado ──────────────
 # 01/02 seg — Esgoto silencioso
 ("2027-02-01", "07:30", dict(kind="question", label="Você sabia?", title="Dá pra calar o barulho do esgoto do vizinho de cima.", sub="Reel às 17h30")),
 ("2027-02-01", "12:15", dict(kind="stat", label="Duratop XR", num="7 dB", line="com 1 litro por segundo", sub="ensaio Fraunhofer IBP, Alemanha")),
 ("2027-02-01", "18:30", dict(kind="poll", label="Enquete", title="Barulho de esgoto já virou reclamação na sua obra?", **N("Enquete 'Já virou' / 'Nunca'"))),
 # 02/02 ter — Duratop × PVC × ferro
 ("2027-02-02", "07:30", dict(kind="big", label="Curiosidade", title="Óleo quente de fritura vai pelo esgoto todo dia. O PVC sofre.")),
 ("2027-02-02", "12:15", dict(kind="big", label="Bônus: calha sifônica", title="Telhado drenado com tubo menor e sem caimento. Duratop Sifonix.")),
 ("2027-02-02", "18:30", dict(kind="quiz", label="Quiz", title="Qual aguenta esgoto quente?", **N("Teste (quiz) — A) PVC  B) Duratop — certa: B"))),
 # 03/02 qua — Master Kit
 ("2027-02-03", "07:30", dict(kind="big", label="Bastidor do mercado", title="Pediu Master Kit pra Tecnofluidos? Quem monta é a MYB.")),
 ("2027-02-03", "12:15", dict(kind="photo", photo=T + "fabrica_kits_registros_estoque_01.jpg", label="Master Kit", title="100% testado, etiquetado por tipologia", sub="Montadora oficial Tecnofluidos")),
 ("2027-02-03", "18:30", dict(kind="cta", label="Orce seu Master Kit", title="Manda a tipologia e a quantidade", link=WA)),
 # 04/02 qui — Ar-condicionado sem cobre
 ("2027-02-04", "07:30", dict(kind="question", label="Você sabia?", title="A linha do ar-condicionado também não precisa ser de cobre.", sub="Às 17h30 no feed")),
 ("2027-02-04", "12:15", dict(kind="stat", label="Sigas Air Tec", num="45 bar", line="−40 a 95 °C", sub="R410A · R32 · R22 · split, multi split e VRF")),
 ("2027-02-04", "18:30", dict(kind="poll", label="Enquete", title="Sua obra já entrega a infra de ar-condicionado?", **N("Enquete 'Já entrega' / 'Ainda não'"))),
 # 05/02 sex — Tubo-guia
 ("2027-02-05", "07:30", dict(kind="big", label="Curiosidade", title="Dá pra trocar o tubo sem quebrar o azulejo.")),
 ("2027-02-05", "12:15", dict(kind="photo", photo=C + "kit_chicote_render.jpg", label="PERT com tubo-guia", title="Do manifold ao ponto, sem emenda", sub="Manutenção sem quebra")),
 ("2027-02-05", "18:30", dict(kind="cta", label="Bom fim de semana!", title="Quer o levantamento da sua obra? Manda o projeto", link=WA)),
]

STORIES = []
for n, (d, t, s) in enumerate(_raw, start=118):
    s.update(id=f"S{n:03d}", date=d, time=t)
    s.setdefault("sched", "auto")
    STORIES.append(s)
