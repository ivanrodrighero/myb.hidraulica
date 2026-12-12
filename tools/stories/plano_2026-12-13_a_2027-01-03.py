# Stories MYB de 13/12/2026 a 03/01/2027: 3 por dia (7h30, 12h15, 18h30).
# sched: "auto" (Buffer publica) ou "notif" (lembrete: colar o sticker no app).
F = "midia/acervo-fabrica/fotos/"
F9, F10, F11 = F + "2026-12-09/", F + "2026-12-10/", F + "2026-12-11/"
WA = "https://wa.me/5511988200543"

_raw = [
 # 13/12 dom — feed: Post Galpão
 ("2026-12-13", "07:30", dict(kind="photo", photo=F11 + "galpao_myb.jpg", label="Domingo na MYB", title="O galpão descansa.\nOs kits de segunda já estão prontos.")),
 ("2026-12-13", "12:15", dict(kind="teaser", label="Hoje no feed", title="Estoque e fábrica prontos pra sua obra", sub="Até 20 mil kits por mês")),
 ("2026-12-13", "18:30", dict(kind="cta", label="Antes do recesso", title="Mande o projeto ainda este ano", sub="Recesso de 23/12 a 03/01", link=WA)),
 # 14/12 seg — feed: Reel 05 PEX zero conexão
 ("2026-12-14", "07:30", dict(kind="photo", photo=F + "linha_montagem_vista_aerea.jpg", label="Bastidores", title="Segunda começa na bancada.", sub="Cada kit montado e conferido antes de sair")),
 ("2026-12-14", "12:15", dict(kind="teaser", label="Reel novo", title="Zero conexão dentro da parede", sub="O sistema PEX ponto a ponto, no feed")),
 ("2026-12-14", "18:30", dict(kind="poll", label="Enquete", title="Na sua obra, a hidráulica é montada onde?", sched="notif",
                              text="STICKER: Enquete 'No canteiro' / 'Vem pronta' — cole na área iluminada antes de publicar")),
 # 15/12 ter — Você sabia?
 ("2026-12-15", "07:30", dict(kind="question", label="Você sabia?", title="O kit pode chegar na obra identificado por unidade?", sub="A resposta sai ao meio-dia 👀")),
 ("2026-12-15", "12:15", dict(kind="photo", photo=F9 + "parede-hidraulica/parede_hidraulica_05_travessas.jpg", label="Você sabia?", title="Cada chapa sai da fábrica com nome e função.", sub="Fixação do aquecedor, ponto do tanque, esgoto do tanque…")),
 ("2026-12-15", "18:30", dict(kind="quiz", label="Quiz", title="Qual destas NÃO faz parte da parede hidráulica?", sched="notif",
                              text="STICKER: Teste (quiz) — A) Fixação do aquecedor  B) Ponto do tanque  C) Manifold — certa: C. Cole na área iluminada antes de publicar")),
 # 16/12 qua — feed: Reel planejamento 2027
 ("2026-12-16", "07:30", dict(kind="teaser", label="Hoje no feed", title="Janeiro chega rápido.", sub="Reel de planejamento 2027 ao meio-dia", hint="fica de olho no feed ↑")),
 ("2026-12-16", "12:15", dict(kind="stat", label="Capacidade", num="20 mil", line="kits por mês", sub="na fábrica MYB")),
 ("2026-12-16", "18:30", dict(kind="cta", label="Planejamento 2027", title="Reserve capacidade para janeiro", sub="Envie o projeto ainda este ano", link=WA)),
 # 17/12 qui — Prova
 ("2026-12-17", "07:30", dict(kind="photo", photo=F + "carga_caminhao_kits_azuis_placa_borrada.jpg", label="Prova", title="Sai da fábrica pronto.\nChega na obra pronto.")),
 ("2026-12-17", "12:15", dict(kind="stat", label="Estudo comparativo", num="−17%", line="no custo do shaft", sub="450 unidades · resultado varia conforme o projeto")),
 ("2026-12-17", "18:30", dict(kind="ask", label="Caixa de perguntas", title="O que você quer ver no nosso feed em 2027?", sched="notif",
                              text="STICKER: Caixa de perguntas 'Pede aqui' — cole na área iluminada antes de publicar")),
 # 18/12 sex — feed: Reel 02 Valor do kit
 ("2026-12-18", "07:30", dict(kind="big", label="Sextou na obra", title="“Quanto custa\no kit?”", sub="Depende. E a gente explica no Reel de hoje.", xl=True)),
 ("2026-12-18", "12:15", dict(kind="big", label="A resposta", title="Diâmetro + número de pontos.", sub="É isso que define o valor do kit.")),
 ("2026-12-18", "18:30", dict(kind="cta", label="Bom fim de semana!", title="Manda a planta com os diâmetros", sub="A gente passa o valor fechado", link=WA)),
 # 19/12 sáb — Produto em foco
 ("2026-12-19", "07:30", dict(kind="photo", photo=F9 + "kit-chuveiro/kit_chuveiro_ppr_02_misturador.jpg", label="Produto em foco", title="Kit chuveiro PPR", sub="Montado, testado e pronto pra instalar")),
 ("2026-12-19", "12:15", dict(kind="versus", label="Comparação", title="Onde a hidráulica é montada faz diferença",
                              left=["Montado na obra", "Cada unidade de um jeito", "Sobra e retrabalho", "Teste só no fim"],
                              right=["Kit MYB", "Igual em toda unidade", "Sem sobra no canteiro", "Testado na fábrica"])),
 ("2026-12-19", "18:30", dict(kind="big", label="Sim… mas", title="Todo jeito “barato” de fazer hidráulica tem um “mas”.", sub="Qual pesa mais na sua obra?")),
 # 20/12 dom — feed: Carrossel Carenagem Pia
 ("2026-12-20", "07:30", dict(kind="photo", photo=F11 + "carenagem_plastica_pia_instalada_01.jpg", label="Bom domingo", title="Debaixo da pia também é acabamento.")),
 ("2026-12-20", "12:15", dict(kind="teaser", label="Hoje no feed", title="Carenagem plástica da pia", sub="Arrasta o carrossel e vê como fica")),
 ("2026-12-20", "18:30", dict(kind="cta", label="Última semana", title="Último prazo antes do recesso", sub="Mande o projeto até 22/12", link=WA)),
 # 21/12 seg — feed: Reel 04 5 erros
 ("2026-12-21", "07:30", dict(kind="photo", photo=F + "kits_registros_estoque_01.jpg", label="Bastidores", title="Última segunda antes do recesso.", sub="Fábrica a todo vapor")),
 ("2026-12-21", "12:15", dict(kind="teaser", label="Reel novo", title="5 erros que atrasam a sua obra", sub="Qual você já viu?")),
 ("2026-12-21", "18:30", dict(kind="poll", label="Enquete", title="Qual erro mais aparece na sua obra?", sched="notif",
                              text="STICKER: Enquete 'Material picado' / 'Vários fornecedores' — cole na área iluminada antes de publicar")),
 # 22/12 ter — Caos x calma (manual)
 ("2026-12-22", "07:30", dict(kind="photo", photo=F + "kits_ppr_verde_02.jpg", label="Você sabia?", title="Kit montado em bancada sai igual em toda unidade.")),
 ("2026-12-22", "12:15", dict(kind="big", label="Caos x calma", title="Na obra: caos.\nNa fábrica: calma.", sub="Sua obra está mais pra qual?", xl=True)),
 ("2026-12-22", "18:30", dict(kind="cta", label="Amanhã começa o recesso", title="Mande o projeto hoje", sub="Respondemos tudo na volta, a partir de 04/01", link=WA)),
 # 23/12 qua — Wrapped (manual) — recesso: só Stories automáticos daqui até 03/01
 ("2026-12-23", "07:30", dict(kind="teaser", label="Hoje no feed", title="MYB Wrapped 2026", sub="Arrasta pra ver o nosso ano")),
 ("2026-12-23", "12:15", dict(kind="big", label="2026", title="Cyrela, Even, Vivaz e Vibra construíram com a MYB.", sub="Obrigado pela confiança!")),
 ("2026-12-23", "18:30", dict(kind="big", label="Recesso", title="De 23/12 a 03/01.", sub="O atendimento volta em 04/01. Os posts continuam por aqui 😉", xl=True)),
 # 24/12 qui — feed: Post Kit Chicote
 ("2026-12-24", "07:30", dict(kind="photo", photo=F11 + "kit_chicote_flexivel_canopla_vaso.jpg", label="Produto em foco", title="Kit chicote: vai junto com o kit.")),
 ("2026-12-24", "12:15", dict(kind="big", label="Véspera de Natal", title="O melhor presente pra obra: kit que chega pronto. 🎁")),
 ("2026-12-24", "18:30", dict(kind="big", label="Feliz Natal", title="Boas festas!", sub="Obrigado por construir com a MYB em 2026", xl=True)),
 # 25/12 sex — feed: Post Feliz Natal
 ("2026-12-25", "07:30", dict(kind="big", label="Feliz Natal", title="Hoje a obra para.\nA gente também.")),
 ("2026-12-25", "12:15", dict(kind="photo", photo=F + "kits_pex_vermelho_estoque.jpg", label="Natal na MYB", title="Vermelho por aqui é PEX de água quente. 🎄")),
 ("2026-12-25", "18:30", dict(kind="photo", photo=F + "kits_ppr_verde_01.jpg", label="Natal na MYB", title="E o verde é PPR. 🎄", sub="Boas festas!")),
 # 26/12 sáb — feed: Post Tampa de Inspeção
 ("2026-12-26", "07:30", dict(kind="photo", photo=F11 + "tampa_inspecao_plastica_shaft.jpg", label="Produto em foco", title="Tampa de inspeção", sub="Acesso ao shaft sem quebrar parede")),
 ("2026-12-26", "12:15", dict(kind="versus", label="Manutenção", title="Precisou mexer no shaft?",
                              left=["Sem acesso", "Quebra a parede", "Refaz o acabamento"],
                              right=["Shaft visitável", "Abre a tampa", "Inspeciona e fecha"])),
 ("2026-12-26", "18:30", dict(kind="big", label="Bom sábado", title="Manutenção sem quebra-quebra.", sub="É pra isso que existe o shaft visitável.")),
 # 27/12 dom — feed: Carrossel Adivinha a peça
 ("2026-12-27", "07:30", dict(kind="big", label="Desafio", title="Você reconhece uma peça só pelo detalhe?", sub="Desafio no feed às 10h")),
 ("2026-12-27", "12:15", dict(kind="teaser", label="Hoje no feed", title="Adivinha a peça", sub="Comenta antes de arrastar até o fim")),
 ("2026-12-27", "18:30", dict(kind="big", label="Bom domingo", title="Última semana de 2026.", sub="Como a sua obra fecha o ano?")),
 # 28/12 seg — feed: Reel Lavatório
 ("2026-12-28", "07:30", dict(kind="photo", photo=F10 + "kit-chassi-lavatorio/kit_chassi_lavatorio_01.jpg", label="Bastidores", title="Kit chassi para lavatório", sub="Estrutura galvanizada com registros de água fria e quente")),
 ("2026-12-28", "12:15", dict(kind="teaser", label="Reel novo", title="Lavatório pronto, unidade por unidade")),
 ("2026-12-28", "18:30", dict(kind="photo", photo=F10 + "carenagem-metalica-lavatorio/carenagem_metalica_lavatorio_04.jpg", label="Acabamento", title="Por cima do kit, a carenagem.", sub="Metálica ou plástica, na medida do projeto")),
 # 29/12 ter — feed: Post PEX
 ("2026-12-29", "07:30", dict(kind="question", label="Você sabia?", title="Dá pra fazer a hidráulica com menos conexões?", sub="Spoiler no feed de hoje")),
 ("2026-12-29", "12:15", dict(kind="photo", photo=F11 + "painel_pex_tubotherm.jpg", label="Sistema PEX", title="Sistema flexível em PEX", sub="União por anel deslizante (NBR 15939)")),
 ("2026-12-29", "18:30", dict(kind="big", label="Você sabia?", title="Menos conexão, menos ponto de vazamento.")),
 # 30/12 qua — feed: Carrossel Checklist 2027
 ("2026-12-30", "07:30", dict(kind="teaser", label="Hoje no feed", title="Checklist 2027", sub="5 decisões de hidráulica antes da obra começar")),
 ("2026-12-30", "12:15", dict(kind="big", label="Planejamento 2027", title="Hidráulica se decide no projeto, não no canteiro.")),
 ("2026-12-30", "18:30", dict(kind="cta", label="Comece 2027 adiantado", title="Mande o projeto agora", sub="Respondemos a partir de 04/01", link=WA)),
 # 31/12 qui — feed: Post Feliz 2027
 ("2026-12-31", "07:30", dict(kind="big", label="Último dia de 2026", title="Obrigado por cada obra.", xl=True)),
 ("2026-12-31", "12:15", dict(kind="photo", photo=F + "linha_montagem_vista_aerea.jpg", label="2026 na MYB", title="Muita bancada, muito kit, muita obra entregue.")),
 ("2026-12-31", "18:30", dict(kind="big", label="Feliz 2027", title="Que venham as obras!", sub="MYB · Soluções para sua obra", xl=True)),
 # 01/01 sex — feed: Post Metas 2027
 ("2027-01-01", "07:30", dict(kind="big", label="Feliz ano novo", title="2027 começou.", sub="E as metas da obra já estão no feed", xl=True)),
 ("2027-01-01", "12:15", dict(kind="teaser", label="Hoje no feed", title="Metas 2027 da obra", sub="Qual você vai cumprir?")),
 ("2027-01-01", "18:30", dict(kind="big", label="Meta nº 1", title="Zero quebra-quebra na hidráulica.", sub="Começa no projeto.")),
 # 02/01 sáb — feed: Carrossel Lavatório
 ("2027-01-02", "07:30", dict(kind="photo", photo=F10 + "carenagem-plastica-lavatorio/carenagem_plastica_lavatorio_02.jpg", label="Produto em foco", title="Carenagem plástica para lavatório", sub="Várias larguras, com rasgo para o esgoto")),
 ("2027-01-02", "12:15", dict(kind="teaser", label="Hoje no feed", title="Kit chassi + carenagem", sub="Arrasta pra ver como funciona")),
 ("2027-01-02", "18:30", dict(kind="versus", label="Lavatório", title="Como o lavatório chega na unidade",
                              left=["Montado na obra", "Medida no olho", "Acabamento variável"],
                              right=["Kit chassi MYB", "Medida do projeto", "Carenagem padronizada"])),
 # 03/01 dom — feed: Post Volta às obras
 ("2027-01-03", "07:30", dict(kind="photo", photo=F + "carga_caminhao_kits_vermelhos_placa_borrada.jpg", label="Amanhã tem obra", title="Segunda, os caminhões voltam a sair.")),
 ("2027-01-03", "12:15", dict(kind="teaser", label="Hoje no feed", title="A obra volta.\nA MYB também.")),
 ("2027-01-03", "18:30", dict(kind="cta", label="Voltamos amanhã", title="Atendimento a partir de 04/01", sub="Mande o projeto e saia na frente", link=WA)),
]

STORIES = []
for n, (d, t, s) in enumerate(_raw, start=31):
    s.update(id=f"S{n:02d}", date=d, time=t)
    s.setdefault("sched", "auto")
    STORIES.append(s)
