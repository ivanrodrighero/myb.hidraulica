"""Conteúdo das páginas de linha de produto Tecnofluidos. Só dados: a montagem fica em build.py (build_linhas).

Regras: garantia e números são sempre do fabricante; prazo de garantia só onde o material do fabricante informa;
nada de piso aquecido, tabela de preço ou kit concorrente; esgoto é "sistema", nunca "kit".
Fotos em assets/img/tf (originais em midia/tecnofluidos, branch midia-tf).
"""
PDF = "https://www.tecnofluidos.com.br/pdf/"
YT = "https://www.youtube.com/watch?v="

LINHAS = [
dict(
    slug="acqua-system-ppr", nome="Acqua System PPR", cor="--quente", foto="ppr-linha",
    alt="Linha Acqua System em PPR verde: tubos em pé cercados por conexões, registros e peças com rosca metálica",
    resumo="Água fria e quente em tubo rígido, unido por termofusão.", meta="20 a 160 mm, PN12, PN20 e PN25",
    titulo="Acqua System PPR: água fria e quente por termofusão",
    seo=("Acqua System PPR: tubos PN12, PN20 e PN25 | MYB", "Tubos e conexões Acqua System em PPR de 20 a 160 mm: classes PN12, PN20 e PN25, tabela de termofusão, norma ABNT NBR 15813 e fornecimento."),
    lead="Tubo rígido de polipropileno para prumadas, barriletes, ramais e kits. Tubo e conexão se fundem a 260 °C e passam a ser uma peça só, sem cola, solda ou rosca aberta no tubo.",
    aside=("Certificação", "<p>Tubos e conexões com certificado ABNT, conforme a ABNT NBR 15813.</p>"),
    uso="""<p>O PPR é a escolha para os trechos de geometria fixa: a prumada que sobe pelo shaft, o barrilete, o cavalete e o kit de chuveiro. Como a junta é fundida, a rede não depende de vedação nem de aperto.</p>
<p>A classe de pressão define onde cada tubo entra. Dá para conferir na obra pela marcação e pelas quatro linhas impressas ao longo do tubo.</p>""",
    tabela=(["Classe", "Onde usar", "Como reconhecer", "Diâmetros"], [
        ["PN12", "Somente água fria", "Marcação branca, 4 linhas azuis", "20 a 160 mm"],
        ["PN20", "Água fria e quente", "Marcação prateada, 4 linhas vermelhas", "20 a 125 mm"],
        ["PN25", "Água quente de alta exigência", "Marcação dourada, 4 linhas vermelhas", "20 a 110 mm"],
        ["Acqua Lúminum X-Treme", "Trechos aparentes, onde a dilatação precisa ser menor", "Verde-escuro, com alma de alumínio", "20 a 90 mm"]]),
    ficha=[["Material", "Polipropileno PPR tipo 3; no X-Treme, PP-RCT com alma de alumínio"], ["Norma", "ABNT NBR 15813, partes 1 e 2"],
        ["Temperatura", "Até 80 °C constantes"], ["União", "Termofusão a 260 °C"],
        ["Garantia", "Do fabricante, contra defeito de fabricação e falha de matéria-prima, com seguro de responsabilidade civil"]],
    figuras=[("ppr-luminum", "Tubo Acqua Lúminum X-Treme em corte: PPR por dentro, camada de alumínio e capa verde-escura", "Acqua Lúminum X-Treme: a camada de alumínio reduz a dilatação do trecho aparente.")],
    pecas=[("ppr-tubos", "Tubos"), ("ppr-cotovelos", "Cotovelos 45° e 90°"), ("ppr-te-rosca", "Tês com rosca metálica"), ("ppr-adaptador", "Luvas e adaptadores"), ("ppr-sela", "Selas de derivação"),
        ("ppr-curva", "Curva de transposição"), ("ppr-registros", "Registros"), ("ppr-canopla", "Canopla e prolongador"), ("ppr-termofusor", "Termofusor"), ("ppr-tesoura", "Tesoura corta-tubos")],
    passos=["Marque e corte o tubo com a tesoura. A serra deixa rebarba.", "Limpe a ponta do tubo e a conexão com papel e álcool. Nunca com água.", "Espere o termofusor chegar a 260 °C.",
        "Encaixe tubo e conexão nos bocais ao mesmo tempo, retos, pelo tempo do diâmetro.", "Retire e una sem girar, até os dois anéis de material se encostarem.", "Deixe esfriar por completo antes de mexer."],
    video=("LQpzK7qegPg", "Termofusão do PPR, passo a passo"),
    extra=("Tempos de termofusão", "<p>Valores do fabricante para placa a 260 °C. Com ambiente abaixo de 10 °C, o aquecimento aumenta 50%.</p>",
        ["Diâmetro", "Aquecimento", "Encaixe, no máximo", "Resfriamento", "Profundidade"], [
        [f"{a} mm", f"{b} s", f"{c} s", f"{d} min", f"{p} mm"] for a, b, c, d, p in [
            (20, 5, 4, 2, "12"), (25, 7, 4, 2, "13"), (32, 8, 6, 4, "14,5"), (40, 12, 6, 4, "16"), (50, 18, 6, 4, "18"), (63, 24, 8, 6, "24"),
            (75, 30, 8, 6, "26"), (90, 40, 8, 6, "29"), (110, 50, 10, 8, "32,5"), (125, 58, 11, 10, "41"), (160, 80, 15, 15, "43")]]),
    myb="""<p>A MYB levanta a rede a partir do projeto, define a classe de cada trecho e fornece tubos, conexões e registros. O que se repete por andar pode sair da fábrica montado: <a href="kits-hidraulicos.html">kits de chuveiro</a> e de área de serviço, travessas de registro e <a href="parede-hidraulica.html">parede hidráulica</a>, testados antes da entrega.</p>""",
    faq=[("PN12 serve para água quente?", "Não. O PN12 é só para água fria. Na água quente a especificação é PN20 ou PN25."),
        ("O PPR pode ficar no sol?", "Só com proteção. O trecho aparente precisa de fita de alumínio, espuma ou capa própria contra raios UV."),
        ("Como ligar o PPR ao tubo flexível?", 'Com adaptador de transição. Termofundir PPR direto com PERT não funciona. Veja a linha <a href="acqua-system-flex-pert.html">Acqua System Flex</a>.')],
    docs=[("Manual Acqua System Termofusão", "Manual-Acqua-System-Termofusao-5_18-09-25-v1.pdf")], sistemas=["agua-quente", "agua-fria"], guia=("guia-termofusao-ppr", "Termofusão de PPR: os cuidados na obra")),

dict(
    slug="acqua-system-flex-pert", nome="Acqua System Flex PERT", cor="--quente", foto="flex-linha",
    alt="Três tubos Acqua System Flex, azul, vermelho e branco, ligados a cotovelos de PPR verdes",
    resumo="Tubo flexível para levar água fria e quente até o ponto, com menos conexões.", meta="16 a 32 mm, azul, vermelho e branco",
    titulo="Acqua System Flex: PERT para os ramais de água",
    seo=("Tubo PERT Acqua System Flex, 16 a 32 mm | MYB", "Tubo PERT tipo II para água fria e quente: garantia de 50 anos com seguro do fabricante, raio de curva de 5 vezes o diâmetro e duas formas de união."),
    lead="Tubo flexível de polietileno PE-RT tipo II para os ramais que correm dentro do drywall. Sai do registro e chega ao ponto numa peça só, sem conexão no meio do caminho.",
    aside=("Garantia do fabricante", "<p>50 anos no PERT, com apólice de seguro, para tubo, conexão e válvula da linha.</p>"),
    uso="""<p>O PERT entra onde o traçado muda de direção várias vezes: lavatório, vaso, ducha, cozinha e área de serviço. Curva a frio, então dispensa boa parte dos cotovelos. Menos conexão significa menos hora de montagem e menos pontos a conferir.</p>
<ul>
  <li><strong>A cor separa a rede.</strong> Azul na água fria e vermelho na água quente.</li>
  <li><strong>O tubo é opaco.</strong> O azul e o vermelho deixam passar menos de 0,2% da luz, o que impede a formação de algas.</li>
  <li><strong>Dá para trocar sem quebrar.</strong> Instalado dentro de tubo-guia, o tubo é substituído sem abrir o acabamento.</li>
</ul>""",
    tabela=(["Diâmetro", "Espessura da parede", "Raio mínimo de curva", "Rolo"], [["16 mm", "1,8 mm", "80 mm", "100 m"], ["20 mm", "1,9 mm", "100 mm", "100 m"], ["25 mm", "2,3 mm", "125 mm", "50 m"], ["32 mm", "2,9 mm", "160 mm", "50 m"]]),
    ficha=[["Material", "PE-RT tipo II"], ["Norma", "ISO 22391"], ["Pressão", "10 bar na água fria e 6 bar na água quente a 70 °C"], ["Curva a frio", "Raio mínimo de 5 vezes o diâmetro"],
        ["União", "Abraçadeira de orelha (crimpagem) ou anel deslizante"], ["Ligação com o PPR", "Por adaptador de transição"], ["Garantia", "50 anos, do fabricante, com apólice de seguro"]],
    figuras=[("flex-expansao", "Ilustração da ferramenta prensando o anel deslizante no tubo vermelho ligado ao PPR", "Anel deslizante: a ferramenta empurra o anel até encostar na conexão."),
        ("flex-abracadeira", "Ilustração do alicate fechando a abraçadeira no tubo azul sobre conexão de latão", "Abraçadeira de orelha: o alicate só solta quando o fechamento está completo.")],
    pecas=[],
    passos=["Corte o tubo reto, com tesoura.", "Coloque a abraçadeira na ponta do tubo.", "Empurre o tubo até a extremidade da conexão.", "Encoste a abraçadeira na conexão.", "Feche a orelha com o alicate. Ele só solta quando fecha por completo.", "Confira a união a olho."],
    passos_nota="Passos da crimpagem com abraçadeira. Na união por anel deslizante, o tubo é alargado antes de receber a conexão. Os dois sistemas têm peças próprias e não se misturam.",
    video=("hp3xjupszWc", "União com abraçadeira, passo a passo"),
    extra=None,
    myb="""<p>O PERT é o tubo dos <a href="kits-hidraulicos.html">kits de chuveiro e dos kits chicote</a> da MYB. Os chicotes chegam cortados na medida e com as conexões prensadas, prontos para ligar banho, cozinha, lavabo e varanda. Também fornecemos rolos, conexões e adaptadores para quem monta na obra.</p>""",
    faq=[("PERT ou PPR?", 'Os dois na mesma obra, cada um no seu trecho: PPR nas prumadas e nos kits rígidos, PERT nos ramais. O <a href="guia-ppr-pex-pert.html">guia de tubos</a> compara trecho a trecho.'),
        ("Posso usar com aquecedor a gás?", "Sim, dentro dos limites do fabricante: 6 bar a 70 °C na água quente."),
        ("O que mantém a garantia?", "Usar tubo, conexão e válvula da própria linha, seguir o manual e testar a pressão antes de fechar a parede.")],
    docs=[("Manual Acqua System Flex", "Manual-Acqua-System-Flex-15-09-2025.pdf")], sistemas=["agua-quente", "agua-fria"], guia=("guia-ppr-pex-pert", "PPR, PEX ou PERT: qual tubo usar em cada trecho")),

dict(
    slug="sigas-termofusao", nome="Sigas Termofusão", cor="--gas", foto="sigast-linha",
    alt="Linha Sigas Termofusão: tubos amarelos em pé cercados por conexões, adaptadores metálicos e registros",
    resumo="Rede de gás em aço com capa de polietileno, unida por termofusão.", meta="20 a 110 mm, gás natural e GLP",
    titulo="Sigas Termofusão: a rede de gás do prédio, sem cobre",
    seo=("Sigas Termofusão: tubos de gás de 20 a 110 mm | MYB", "Tubo Sigas Termofusão para gás natural e GLP: aço com polietileno, 20 a 110 mm, 1,5 bar, normas ABNT e garantia de 50 anos do fabricante."),
    lead="Tubo de aço galvanizado revestido de polietileno para prumadas, centros de medição e ramais de gás natural e GLP. O aço dá resistência, o polietileno protege da corrosão e a termofusão elimina solda e vedante.",
    aside=("Garantia do fabricante", "<p>50 anos por escrito, com seguro de responsabilidade civil de US$ 500 mil.</p>"),
    uso="""<p>É a rede principal: sobe pela prumada, monta o centro de medição e distribui o gás até a entrada de cada unidade. Dali em diante, o <a href="sigas-flex.html">Sigas Flex</a> leva até o fogão e o aquecedor.</p>
<ul>
  <li><strong>Montagem até 3 vezes mais rápida que o cobre</strong>, no comparativo do fabricante para um tê de 2" em prédio de 20 andares.</li>
  <li><strong>Sem valor de sucata.</strong> O tubo não interessa a quem furta cobre no canteiro.</li>
  <li><strong>Começa por qualquer ponto.</strong> A montagem não precisa seguir uma ordem única.</li>
</ul>""",
    tabela=None,
    ficha=[["Construção", "Aço galvanizado de no mínimo 0,8 mm com capa de polietileno de no mínimo 2,3 mm"], ["Diâmetros", "20, 25, 32, 40, 50, 63, 75, 90 e 110 mm"], ["Pressão máxima de serviço", "1,5 bar"],
        ["Gases", "Gás natural e GLP"], ["Identificação", "4 linhas pretas ao longo do tubo"], ["Normas", "ABNT NBR 17247-1 e 2 (sistema) e ABNT NBR 15526 (instalação)"], ["Certificação", "ABNT 168.006/24 e Bureau Veritas"], ["Garantia", "50 anos, do fabricante"]],
    figuras=[("sigast-vaina-uv", "Linha Sigas completa com a capa preta Vaina UV sobre parte dos tubos e selo das normas ABNT NBR 17247", "Os tubos pretos são a capa Vaina UV, que protege do sol o trecho aparente.")],
    pecas=[("sigast-tubos", "Tubos"), ("sigast-luva", "Luvas"), ("sigast-cotovelo", "Cotovelos"), ("sigast-te", "Tês"), ("sigast-adaptador", "Adaptadores com rosca"), ("sigast-curva", "Curva de transposição"), ("sigast-registro", "Registros")],
    passos=["Corte com corta-tubos radial ou serra fina. Nunca com esmerilhadeira, que queima a área de fusão.", "Tire a rebarba do aço com lima redonda.", "Marque a profundidade no tubo e limpe com álcool.", "Aqueça tubo e conexão nos bocais, a 260 °C, pelo tempo do diâmetro.", "Una reto, sem girar.", "Espere esfriar antes de movimentar."],
    passos_nota="Nunca termofunda tubos e conexões de marcas diferentes. A instalação precisa de profissional treinado no sistema e de ensaio de estanqueidade conforme a norma.",
    video=("lZvVWX77cig", "Termofusão do Sigas, passo a passo"),
    extra=("Cuidados no projeto", """<ul>
  <li><strong>Sol:</strong> no trecho aparente, usar a capa Vaina UV ou fita aluminizada.</li>
  <li><strong>Fogão:</strong> manter a rede aparente a pelo menos 10 cm.</li>
  <li><strong>Fixação:</strong> suportes metálicos, a cada 2 m em área não habitável.</li>
  <li><strong>Mudança de direção:</strong> com cotovelo ou curva da linha. O tubo não deve ser dobrado.</li>
</ul>""", None, None),
    myb="""<p>A MYB levanta a rede a partir do projeto de gás e fornece tubos, conexões, registros e proteção. Na <a href="parede-hidraulica.html">parede hidráulica</a>, o suporte do medidor já sai da fábrica na posição do projeto.</p>""",
    faq=[("Serve para GLP?", "Sim. Atende gás natural e GLP."), ("Pode ser enterrado?", "Sim, seguindo o manual do fabricante e a ABNT NBR 15526. Para trecho enterrado, a linha indicada é a de termofusão, não a flexível."),
        ("O Corpo de Bombeiros aceita?", 'O fabricante tem aprovações em vários estados e concessionárias. Veja a lista em <a href="certificacoes-e-normas.html">certificações e normas</a> e confirme a exigência local no projeto.')],
    docs=[("Manual Sigas Termofusão", "Manual-Sigas-Termofusao-19-03-2026.pdf"), ("Folheto Sigas", "Folheto-Sigas-19-03-2026.pdf")], sistemas=["gas"], guia=("guia-gas-sem-cobre", "Tubulação de gás sem cobre: prumada e ramal")),

dict(
    slug="sigas-flex", nome="Sigas Flex", cor="--gas", foto="sigasf-corte",
    alt="Conexão prensada do Sigas Flex em corte: porca, corpo de latão, anéis de vedação e anel de aço inox sobre o tubo amarelo",
    resumo="Tubo multicamada para levar o gás do medidor ao fogão.", meta="16 a 32 mm, até 5 bar",
    titulo="Sigas Flex: do medidor ao fogão com conexão prensada",
    seo=("Sigas Flex: tubo multicamada para gás | MYB Hidráulica", "Tubo flexível Sigas Flex para gás natural e GLP: camadas, diâmetros de 16 a 32 mm, 5 bar, raios de curva, normas e passo a passo da prensagem."),
    lead="Tubo flexível com alma de alumínio para os ramais internos de gás. A equipe monta o trecho inteiro, corrige o que for preciso e prensa tudo no final.",
    aside=("Garantia do fabricante", "<p>30 anos para tubo, conexão e válvula da linha.</p>"),
    uso="""<p>O Sigas Flex faz o caminho dentro da unidade, do medidor até o fogão, o aquecedor e a churrasqueira. Acompanha a parede com curvas suaves e usa menos conexões que a rede rígida. Vem em amarelo e em branco com proteção contra o sol.</p>
<p>Com a rede principal em <a href="sigas-termofusao.html">Sigas Termofusão</a>, a passagem de uma linha para a outra é direta, por adaptador, sem rosca.</p>""",
    tabela=(["Diâmetro", "Raio mínimo à mão", "Raio mínimo com ferramenta"], [["16 mm", "80 mm", "50 mm"], ["20 mm", "100 mm", "60 mm"], ["26 mm", "130 mm", "80 mm"], ["32 mm", "160 mm", "100 mm"]]),
    ficha=[["Construção", "Polietileno, alumínio e polietileno, unidos por adesivo"], ["Diâmetros", "16, 20, 26 e 32 mm"], ["Pressão máxima", "5 bar"], ["Temperatura", "−20 a 60 °C"], ["Conexão", "Latão, com anel de prensar em aço inox"],
        ["Normas", "ABNT NBR 16821, ISO 17484 e UNI TS 11344"], ["Certificação", "DVGW para tubo e conexões"], ["Garantia", "30 anos, do fabricante"]],
    figuras=[("sigasf-camadas", "Tubo Sigas Flex em camadas, com as legendas PE-X/PE, adesivo, alumínio, adesivo e PE-X/PE", "As cinco camadas do tubo. O alumínio mantém a curva no lugar."),
        ("sigasf-transicao", "Tubo rígido Sigas Termofusão com adaptador de onde sai o tubo Sigas Flex, ampliado num círculo", "Passagem do Sigas Termofusão para o Sigas Flex, direto no tubo principal."),
        ("sigasf-prensagem", "Instalador de camiseta amarela prensa a conexão do tubo Sigas Flex com ferramenta manual", "Prensagem com ferramenta manual, perfil B.")],
    pecas=[("sigasf-tubos", "Rolos amarelo e branco"), ("sigasf-cotovelos", "Cotovelos"), ("sigasf-tes", "Tês"), ("sigasf-adaptadores", "Adaptadores com rosca"), ("sigasf-registros", "Registros"), ("sigasf-ferramentas", "Maleta de ferramentas")],
    passos=["Corte o tubo reto, com tesoura.", "Calibre e chanfre a ponta. Sem chanfro, o tubo danifica a vedação.", "Insira até o tubo aparecer na janela da conexão.", "Monte o trecho e corrija o que for preciso.", "Prense até os cabos da ferramenta ficarem paralelos.", "Confira os dois anéis marcados no metal. Sem eles, a união falhou."],
    passos_nota="Depois de prensada, a união não pode ser torcida. A rede só entra em serviço depois do ensaio de estanqueidade.",
    video=("Bhd6narkX7I", "Montagem e prensagem do Sigas Flex"),
    extra=None,
    myb="""<p>A MYB levanta os ramais por tipologia, separa tubo, conexões e registros por unidade e fornece junto com a prumada em Sigas Termofusão. No ponto do fogão, a <a href="kits-hidraulicos.html">carenagem metálica</a> dá o acabamento.</p>""",
    faq=[("Pode ser enterrado?", 'Para trecho enterrado, use o <a href="sigas-termofusao.html">Sigas Termofusão</a>.'), ("Preciso de ferramenta especial?", "Sim: tesoura, calibrador com chanfro e prensa com perfil B. A maleta da linha traz o conjunto."), ("Serve para água?", 'Não. É uma linha de gás. Para água, a flexível é a <a href="acqua-system-flex-pert.html">Acqua System Flex</a>.')],
    docs=[("Manual Sigas Flex", "Manual-Sigas-Flex-19-03-2026v1.pdf"), ("Folheto Sigas", "Folheto-Sigas-19-03-2026.pdf")], sistemas=["gas"], guia=("guia-gas-sem-cobre", "Tubulação de gás sem cobre: prumada e ramal")),

dict(
    slug="sigas-air-tec", nome="Sigas Air Tec", cor="--ar", foto="airtec-linha",
    alt="Rolo de tubo preto Sigas Air Tec com adaptador e luva de prensar à frente",
    resumo="Linha frigorígena em multicamada para split, multi split e VRF.", meta="14 a 20 mm, R410A e R32",
    titulo="Sigas Air Tec: ar-condicionado sem tubo de cobre",
    seo=("Sigas Air Tec: tubo de ar-condicionado sem cobre | MYB", "Tubo multicamada Sigas Air Tec para split, multi split e VRF: R410A e R32, até 45 bar, −40 a 95 °C e garantia de 20 anos do fabricante."),
    lead="Tubo multicamada para levar o fluido refrigerante entre a evaporadora e a condensadora. A conexão é prensada, sem solda e sem chama dentro do apartamento.",
    aside=("Garantia do fabricante", "<p>20 anos para tubos e conexões, com instalação conforme a ASTM F3346-19 e o manual.</p>"),
    uso="""<p>A linha atende split, multi split e VRF. Na obra, entra no lugar do cobre na infraestrutura de cada unidade, com três ganhos práticos:</p>
<ul>
  <li><strong>Sem solda.</strong> Corta, chanfra e prensa.</li>
  <li><strong>Menos vibração.</strong> O tubo transmite menos ruído da condensadora para a parede.</li>
  <li><strong>Menos furto.</strong> Não há cobre no trecho.</li>
</ul>""",
    tabela=None,
    ficha=[["Construção", "PE-RT, alumínio e PE-RT, na cor preta"], ["Medidas", "14, 16, 18 e 20 mm, equivalentes a 1/4\", 3/8\", 1/2\" e 5/8\""], ["Pressão", "40 bar de trabalho, 45 bar no máximo"], ["Temperatura", "−40 a 95 °C"],
        ["Fluidos", "R410A, R32, R22, R134A e R407A"], ["Norma", "ASTM F3346-19"], ["Rolo", "100 m"], ["Garantia", "20 anos, do fabricante"]],
    figuras=[("airtec-corte", "Conexão prensada do Sigas Air Tec em corte, com o corpo de latão dentro do tubo e os anéis de vedação", "A conexão por dentro: latão, anéis de vedação e anel prensado sobre o tubo."),
        ("airtec-camadas", "Tubo Sigas Air Tec em camadas, com as legendas PE-RT, adesivo, alumínio, adesivo e PE-RT", "As camadas do tubo, com o alumínio no meio."),
        ("airtec-aplicacao", "Desenho de uma casa com split e multi split e de um prédio com sistema VRF ligados por tubulação", "Split, multi split e VRF: o mesmo tubo nos três sistemas.")],
    pecas=[("airtec-adaptador", "Adaptador com rosca"), ("airtec-luva", "Luva de prensar"), ("airtec-conexao", "Conexão montada no tubo")],
    passos=["Corte o tubo com tesoura.", "Chanfre com a ponta virada para baixo, para o resíduo não cair dentro do tubo.", "Insira até o batente da conexão.", "Prense até os cabos da ferramenta ficarem paralelos.", "Rosqueie no equipamento e aperte com duas chaves, sem passar do torque máximo.", "Carregue o gás conforme o fabricante do aparelho."],
    passos_nota="Torque máximo: 10 N·m no tubo de 14 mm, 25 no de 16, 50 no de 18 e 65 no de 20.",
    video=("T2m7gBY7ukI", "Montagem do Sigas Air Tec"),
    extra=None,
    myb="""<p>A infraestrutura de ar-condicionado passa a entrar no mesmo levantamento da água e do gás. A MYB conta metragem, conexões e pontos de espera por tipologia e entrega tudo num pedido só. Veja também a página de <a href="ar-condicionado.html">ar-condicionado</a>.</p>""",
    faq=[("Serve para qualquer aparelho?", "Serve para os fluidos, as pressões e as temperaturas da ficha. Confirme a compatibilidade com o fabricante do ar-condicionado antes de especificar."),
        ("Pode ficar no sol?", "O estoque deve ficar longe do sol e da chuva. Para trecho aparente, siga a proteção e o isolamento térmico indicados no manual.")],
    docs=[("Manual Sigas Air Tec", "Manual-Sigas-Air-Tec-4-9-2026.pdf")], sistemas=["ar-condicionado"], guia=("guia-ar-condicionado-multicamada", "Ar-condicionado em multicamada no lugar do cobre")),

dict(
    slug="duratop", nome="Duratop X e XR", cor="--eng", foto="duratop-linha",
    alt="Dois tubos pretos cruzados, Duratop XR na frente e Duratop X atrás, com a bolsa de encaixe visível",
    resumo="Sistema de esgoto em polipropileno, com versão acústica.", meta="40 a 200 mm, junta com anel",
    titulo="Duratop X e XR: sistema de esgoto silencioso e sem cola",
    seo=("Duratop X e XR: sistema de esgoto acústico | MYB", "Sistema de esgoto Duratop em polipropileno, 40 a 200 mm, junta deslizante sem cola. O XR transmite 7 dB a 1 L/s. Tubos, conexões, ralos e calhas."),
    lead="Tubos e conexões de polipropileno preto para o sistema de esgoto do prédio. A junta desliza sobre um anel de vedação e dispensa adesivo. A versão XR foi feita para o morador não ouvir a descarga do vizinho.",
    aside=("Duratop XR", "<p>7 dB com vazão de 1 L/s, em ensaio do instituto Fraunhofer IBP, na Alemanha.</p>"),
    uso="""<p>O Duratop aguenta o que castiga o esgoto comum: água quente de máquina e de pia, óleo de fritura e impacto na obra. Como a junta não é colada, a posição da conexão pode ser ajustada durante a montagem.</p>""",
    tabela=(["Linha", "Onde usar", "Destaque"], [
        ["Duratop X", "Esgoto e ventilação do prédio, inclusive com água quente", "Junta com anel, sem adesivo"],
        ["Duratop XR", "Prumadas ao lado de dormitório e sala, trechos enterrados", "7 dB a 1 L/s, parede reforçada, classe de fogo B2 (DIN 4102)"]]),
    ficha=[["Material", "Polipropileno preto, resistente a impacto e a raios UV"], ["Diâmetros", "40, 50, 63, 75, 110, 160 e 200 mm"], ["União", "Junta deslizante com anel de vedação EN 681-1"], ["Normas do fabricante", "IRAM 13476, partes 1 e 2"], ["Declividade no 110 mm", "De 1:60 a 1:20"], ["Garantia", "Do fabricante, conforme o certificado da linha"]],
    figuras=[],
    pecas=[],
    passos=["Corte a 90°, com serra fina e guia.", "Tire a rebarba e chanfre a ponta.", "Limpe a bolsa e a ponta com pano.", "Passe lubrificante de silicone no anel.", "Empurre até o fundo.", "Recue 1 cm. Essa folga absorve o movimento da tubulação."],
    video=("3COYOrouU-0", "Montagem do Duratop X"),
    extra=("Ralos, calhas e complementos", """<ul>
  <li><strong>Ralos</strong> de 20 × 20 e 30 × 30 cm, com grelha plástica ou de ferro fundido.</li>
  <li><strong>Calhas de piso</strong> para garagem, piscina e pátio, que suportam 1,5 t.</li>
  <li><strong>Ralo linear</strong> de 55 e 75 cm.</li>
  <li><strong>Válvulas</strong> de retenção e antirretorno.</li>
</ul>""", None, None),
    myb="""<p>A MYB fornece todo o sistema de esgoto: tubos, conexões, ralos, calhas e fixação, com quantitativo tirado do projeto. Vai no mesmo pedido da água e do gás.</p>""",
    faq=[("Quando vale especificar o XR?", "Quando a prumada passa ao lado de ambiente de permanência, como dormitório e sala. No restante do prédio, o Duratop X atende."), ("Precisa de cola?", "Não. A vedação é feita pelo anel de borracha da bolsa."), ("Como fixar?", 'Com suportes a cada 1,25 m no 110 mm horizontal em Duratop X, ou 1,65 m no XR. A linha <a href="demafix.html">Demafix</a> tem suporte com borracha para reduzir ruído.')],
    docs=[("Manual Duratop", "Manual-Duratop8-04_02_26.pdf"), ("Catálogo de ralos Duratop", "duratop-21-01-2025.pdf"), ("Catálogo de calhas de piso", "TripticoDuratop_tecnofluidos.pdf")], sistemas=[], guia=None),

dict(
    slug="duratop-sifonix", nome="Duratop Sifonix", cor="--fria", foto="sifonix-ralo",
    alt="Ralo sifônico Duratop Sifonix desmontado: grelha aletada, anel de fixação e saída lateral",
    resumo="Drenagem de chuva por efeito sifão, para grandes coberturas.", meta="Até 10 vezes mais vazão",
    titulo="Duratop Sifonix: drenagem de chuva com menos ralos",
    seo=("Duratop Sifonix: drenagem pluvial sifônica | MYB", "Drenagem sifônica Duratop Sifonix para galpões, shoppings e lajes: até 10 vezes mais vazão, menos ralos e coletores horizontais sem inclinação."),
    lead="Sistema de águas pluviais para galpões, shoppings e grandes lajes. Na chuva forte, o ralo impede a entrada de ar, o tubo enche por completo e a água é puxada pela própria queda.",
    aside=("Vazão", "<p>Em chuva intensa, até 10 vezes a de um ralo convencional, segundo o fabricante.</p>"),
    uso="""<p>Num sistema comum, o tubo trabalha com água e ar e precisa de inclinação e de diâmetro grande. Com o tubo cheio, a mesma chuva desce por menos ralos e tubos mais finos, e o coletor corre reto sob a cobertura.</p>
<ul>
  <li><strong>Coletor horizontal com 0% de inclinação</strong>, que libera altura sob a laje.</li>
  <li><strong>Menos prumadas</strong> e menos escavação no piso.</li>
  <li><strong>Água reunida num ponto</strong>, o que facilita o reaproveitamento.</li>
</ul>""",
    fases=[("sifonix-fase-1", "Chuva fraca.", "A água desce pelas paredes do tubo, como num ralo comum."), ("sifonix-fase-2", "A chuva aumenta.", "O nível sobe no ralo e o sifão começa a se formar."), ("sifonix-fase-3", "Quase cheio.", "A água desce com bolhas de ar e ganha velocidade."), ("sifonix-fase-4", "Tubo cheio.", "Sem ar, o sifão trabalha com a vazão máxima.")],
    tabela=None,
    ficha=[["Aplicação", "Águas pluviais de grandes coberturas"], ["Distância entre ralos", "No máximo 20 m"], ["Tubo", "Duratop X até 8 m de altura e Duratop XR acima disso"], ["Calha", "Largura mínima de 300 mm"], ["Inclinação do coletor", "0%"], ["Ensaio dos ralos", "EN 1253-2"]],
    figuras=[("sifonix-ralo-frente", "Ralo sifônico preto com grelha de aletas em volta e saída vertical", "O ralo montado. As aletas seguram folhas e impedem o redemoinho que puxa ar.")],
    pecas=[], passos=None, video=("cIcJoKvfedM", "Drenagem sifônica"), extra=None,
    myb="""<p>O sistema depende de cálculo: um ralo mal posicionado quebra o sifão. A MYB recebe o projeto da cobertura, encaminha o dimensionamento com o programa do fabricante e fornece ralos, tubos, conexões e fixação.</p>""",
    faq=[("Serve para prédio residencial?", "Rende mais em coberturas grandes. Em laje pequena, o sistema convencional costuma bastar. A engenharia avalia pela área e pela altura."), ("E na chuva fraca?", "Funciona como um ralo comum. O efeito sifão aparece quando a vazão aumenta.")],
    docs=[("Manual Duratop", "Manual-Duratop8-04_02_26.pdf")], sistemas=[], guia=None),

dict(
    slug="demafix", nome="Demafix", cor="--eng", foto="demafix-cremalheira",
    alt="Suporte Demafix com cremalheira prendendo um tubo preto Duratop X sobre perfil metálico",
    resumo="Suportes de encaixe para fixar redes de água e esgoto.", meta="16 a 160 mm",
    titulo="Demafix: fixação de prumadas e ramais",
    seo=("Demafix: suportes para tubos de 16 a 160 mm | MYB", "Suportes Demafix para PPR, PERT e Duratop: autoajustável de 16 a 40 mm, cremalheira de 40 a 160 mm e versão acústica com borracha EPDM."),
    lead="Suportes plásticos de encaixe para tubos de água e esgoto. O mesmo suporte vira ponto fixo ou deslizante, e é isso que controla a dilatação da rede.",
    aside=("Não use em gás", "<p>A NAG 200 indica suporte metálico para o Sigas. O Demafix é para água e esgoto.</p>"),
    uso="""<p>Rede de água quente cresce e encolhe todos os dias. Sem ponto fixo e ponto deslizante no lugar certo, o tubo empena ou força a conexão. O Demafix resolve os dois com a mesma peça, conforme a posição do encaixe.</p>""",
    tabela=(["Modelo", "Diâmetros", "Onde usar"], [["Autoajustável", "16, 20, 25, 32 e 40 mm", "Ramais em PPR e PERT"], ["Cremalheira", "40 a 160 mm", "Prumadas em PPR e Duratop"], ["Cremalheira com borracha", "40 a 160 mm", "Prumadas de esgoto junto a ambientes que pedem silêncio"]]),
    ficha=[["Perfis metálicos", "60 e 120 cm"], ["Borracha acústica", "EPDM"], ["Fixação", "Em perfil, com parafuso e bucha ou em barra roscada"], ["Linhas atendidas", "Acqua System PPR, Acqua System Flex e Duratop"]],
    figuras=[("demafix-autoajustavel", "Suporte Demafix autoajustável prendendo um tubo verde de PPR sobre perfil metálico", "Autoajustável com tubo de PPR. Fecha com a pressão da mão.")],
    pecas=[],
    passos=["Fixe o perfil, o parafuso ou a barra roscada na estrutura.", "Encaixe o suporte. No perfil, ele entra na ranhura e gira 90°.", "Escolha a posição: ponto fixo ou deslizante.", "Coloque o tubo e feche até travar."],
    video=("eQ1E2gfOOYM", "Suportes com cremalheira"), extra=None,
    myb="""<p>A fixação entra no quantitativo da MYB, com os pontos fixos e deslizantes marcados no projeto. Quando a rede sobe pelo <a href="steel-wall.html">Steel Wall</a> ou pela <a href="parede-hidraulica.html">parede hidráulica</a>, a estrutura metálica já traz os apoios de fábrica.</p>""",
    faq=[("Por que não serve para gás?", "O próprio manual do Demafix lembra que a norma argentina NAG 200, seguida pelo Sigas, indica só suportes metálicos."), ("Dá para soltar o tubo depois?", "Sim. O autoajustável abre com a mão ou com chave de fenda, e a cremalheira tem trava que se solta.")],
    docs=[("Manual Demafix", "manual-demafix.pdf")], sistemas=[], guia=None),

dict(
    slug="polytherm", nome="Polytherm", cor="--fria", foto="polytherm-linha",
    alt="Linha Polytherm: tubos pretos e amarelos de vários diâmetros em pé, rolo amarelo e conexões pretas de polietileno",
    resumo="Tubos de PEAD para redes externas de água, gás e drenagem.", meta="20 a 710 mm, PE80 e PE100",
    titulo="Polytherm: PEAD para redes externas e grandes diâmetros",
    seo=("Polytherm: tubos PEAD de 20 a 710 mm | MYB Hidráulica", "Tubos e conexões Polytherm em PEAD PE80 e PE100, de 20 a 710 mm, por termofusão ou eletrofusão, para redes de água, gás, drenagem e indústria."),
    lead="Tubos e conexões de polietileno de alta densidade para a parte da obra que fica fora do prédio: adução, distribuição, gás, drenagem e redes industriais.",
    aside=("Medidas", "<p>De 20 a 710 mm, em PE80 e PE100.</p>"),
    uso="""<p>O PEAD é usado em rede enterrada porque acompanha a acomodação do solo e forma uma linha contínua, sem anel nem flange nas emendas. Atende loteamentos, condomínios, indústrias e entradas de concessionária.</p>""",
    tabela=None,
    ficha=[["Material", "Polietileno de alta densidade, PE80 e PE100"], ["Diâmetros", "20 a 710 mm"], ["União", "Termofusão e eletrofusão"], ["Aplicações", "Redes de água, gás e drenagem, indústria, petróleo e mineração"]],
    figuras=[], pecas=[], passos=None, video=None, extra=None,
    myb="""<p>O fornecimento é sob consulta. Envie o traçado da rede com diâmetro, pressão e fluido, e a engenharia da MYB devolve a especificação com tubos, conexões e tipo de união.</p>""",
    faq=[("PE80 ou PE100?", "Depende da pressão e da espessura de parede do projeto. O PE100 suporta mais pressão com a mesma parede."), ("Atende rede de gás?", "Sim. A especificação segue a norma e a exigência da concessionária local.")],
    docs=[], sistemas=[], guia=None),
]
