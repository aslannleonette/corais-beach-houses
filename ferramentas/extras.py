# Páginas de texto e de destino (executado por gerar_paginas.py).
CRED = re.search(r"credito='(Fotos .*?)'\)\n", (R / 'ferramentas' / 'gerar_paginas.py').read_text(encoding='utf-8'), re.S).group(1)

def zapbtn(msg):
    return f'<a class="btn" href="{ZAP}{msg}" target="_blank" rel="noopener"><img src="/img/coral-sub-branco.png" alt="">Falar no WhatsApp</a>'

def cards():
    return '<div class="w tres">' + ''.join(
        f'<a href="/{p}/"><img class="coral" src="/img/coral-{k}-rosa.png" alt="">{n}</a>'
        for k, p, n in (('casa', 'casa-corais', 'Casa Corais'), ('chales', 'chales-corais', 'Chalés Corais'), ('flats', 'flats-corais', 'Flats Corais'))) + '</div>'

def topo_pg(h1, sub, capa):
    return (f'<div class="w tit"><h1>{h1}</h1><p>{sub}</p></div>\n'
            f'<figure class="w capa-pg"><img src="/img/{capa}.webp" alt="{h1}" fetchpriority="high"></figure>')

def blocos(itens):
    return ''.join(f'<div class="w bloco"><h2>{h}</h2><p>{t}</p></div>' for h, t in itens)

MSG = 'Ol%C3%A1!%20Quero%20conhecer%20as%20casas%20Corais.'

corpo = topo_pg('Como Funciona', 'Do projeto à montagem: as cinco etapas da sua casa de praia no litoral do Rio Grande do Norte.', 'externa') + blocos([
    ('Projeto', 'Tudo começa com uma conversa sobre o terreno, a sua rotina e o que você espera da casa. A partir dos modelos Casa, Chalés ou Flats Corais, o projeto se adapta a você.'),
    ('Documentação', 'Com o projeto definido, é hora de organizar a documentação necessária para construir.'),
    ('Preparação da madeira', 'A madeira é preparada de acordo com o projeto, antes de seguir para o terreno.'),
    ('Montagem', 'A casa é montada no terreno, seguindo o projeto.'),
    ('Entrega', 'Você recebe a casa com as orientações de cuidado e manutenção. Se quiser alugar, a Corais faz a gestão de aluguel e a manutenção.')])
corpo += cards() + f'<div class="w fim"><p class="mais"><a href="/perguntas-frequentes/">Perguntas frequentes ▸</a></p><p>Conte sua ideia para a gente.</p>{zapbtn(MSG)}</div>'
pagina('como-funciona', 'Como Funciona — Do Projeto à Montagem da Sua Casa de Praia | Corais Beach Houses',
       'Entenda as 5 etapas da CORAIS: projeto, documentação, preparação da madeira, montagem e entrega da sua casa de praia no litoral do Rio Grande do Norte.',
       'externa', corpo, {}, MSG)

corpo = topo_pg('Perguntas Frequentes', 'Dúvidas sobre as casas de madeira da Corais.', 'varanda') + blocos([
    ('Quanto custa?', 'Depende do modelo, do terreno e dos acabamentos. O valor é definido depois do estudo do projeto. Chame no WhatsApp para a gente entender o seu caso.'),
    ('Onde vocês constroem?', 'No litoral do Rio Grande do Norte, com foco em São Miguel do Gostoso, Touros e Rio do Fogo.'),
    ('A casa é sob medida?', 'Sim. O projeto se adapta ao terreno e ao cliente, a partir dos modelos Casa Corais, Chalés Corais e Flats Corais.'),
    ('Como é a manutenção da madeira?', 'Na entrega, você recebe as orientações de cuidado e manutenção.'),
    ('Posso comprar para alugar?', 'Pode. A Corais faz a gestão de aluguel e a manutenção.'),
    ('Por onde começo?', 'Por uma conversa no WhatsApp (84) 99461-0913.')])
corpo += cards() + f'<div class="w fim"><p class="mais"><a href="/como-funciona/">Como funciona, do projeto à entrega ▸</a></p><p>Ficou outra dúvida? Vem falar com a Corais.</p>{zapbtn(MSG)}</div>'
pagina('perguntas-frequentes', 'Perguntas Frequentes — Casas de Madeira CORAIS | Corais Beach Houses',
       'Tire suas dúvidas sobre as casas de madeira da CORAIS: orçamento, etapas, onde construímos, manutenção e gestão de aluguel no litoral do RN.',
       'varanda', corpo, {}, MSG)

DEST = [('sao-miguel-do-gostoso', 'São Miguel do Gostoso'), ('touros', 'Touros'), ('rio-do-fogo', 'Rio do Fogo')]

COMER_DESTINO = {'sao-miguel-do-gostoso': 'gostoso', 'rio-do-fogo': 'maracajau'}

def destino(pasta, nome, desc, sub, capa, fotos, itens):
    ch = pasta.replace('-', '')
    figs = ''.join(f'<button type="button" data-g="{ch}" data-i="{i}" aria-label="Ampliar: {a}"><img src="/img/{n}.webp" alt="{a}" loading="lazy"><span>{a}</span></button>'
                   for i, (n, a) in enumerate(fotos))
    outros = ''.join(f'<a href="/{p}/">{n} ▸</a>' for p, n in DEST if p != pasta) + '<a href="/litoral/">O Litoral ▸</a>'
    corpo = (topo_pg(nome, sub, capa) + blocos(itens)
             + f'<div class="w bloco"><h2>Fotos</h2><div class="fotos">{figs}</div></div>'
             + (onde_comer(COMER_DESTINO[pasta]) if pasta in COMER_DESTINO else '')
             + '<div class="w bloco"><h2>Sua casa aqui</h2><p>Conheça os modelos Corais e imagine a sua casa neste litoral.</p></div>' + cards()
             + f'<div class="w fim"><p class="mais">{outros}<a href="/como-funciona/">Como funciona ▸</a><a href="/perguntas-frequentes/">Perguntas frequentes ▸</a></p>{zapbtn(MSG)}</div>')
    pagina(pasta, f'{nome} — Casas de Praia | Corais Beach Houses', desc, capa, corpo, {ch: [nome, [list(f) for f in fotos]]}, MSG, credito=CRED)

destino('sao-miguel-do-gostoso', 'São Miguel do Gostoso',
        'São Miguel do Gostoso, no litoral do RN: Praia de Tourinhos, kitesurf na Ponta do Santo Cristo e a Rua da Xêpa. Conheça as casas de madeira Corais.',
        'Praias, vento e clima de vila no litoral do Rio Grande do Norte.', 'lit-tourinhos',
        [('lit-tourinhos', 'Praia de Tourinhos'), ('lit-santo-cristo', 'Kitesurf no fim de tarde'), ('lit-gostoso-xepa', 'Rua da Xêpa')],
        [('Praias', 'A Praia de Tourinhos reúne formações rochosas e um dos pores do sol mais procurados da região. A Praia do Maceió, central, tem fácil acesso.'),
         ('Vento e kitesurf', 'Os ventos constantes fazem de Gostoso um destino conhecido pelo kitesurf e pelo windsurf. A Ponta do Santo Cristo é um dos pontos fortes.'),
         ('A Rua da Xêpa', 'Bares, lojas, restaurantes e a vida noturna de Gostoso se encontram aqui, no clima de vila que dá vontade de voltar.')])

destino('touros', 'Touros',
        'Touros, a esquina do Brasil: Farol do Calcanhar, praias calmas e o Marco de Touros. Conheça as casas de praia em madeira da Corais no litoral do RN.',
        'A "esquina do Brasil", onde o litoral faz a curva.', 'lit-touros-farol',
        [('lit-touros-farol', 'Farol do Calcanhar'), ('lit-touros-praia', 'Praia em Touros')],
        [('Farol do Calcanhar', 'Um dos maiores faróis do Brasil e o grande símbolo da cidade.'),
         ('Praias calmas', 'O mar de Touros convida a dias sem pressa, entre coqueiros e barcos de pesca.'),
         ('Marco do descobrimento', 'Touros guarda a história do Marco de Touros, marco de pedra deixado por navegadores portugueses nos primeiros anos da chegada ao Brasil. O original está preservado em Natal.')])

destino('rio-do-fogo', 'Rio do Fogo',
        'Rio do Fogo, no litoral do RN: parrachos e piscinas naturais, Pititinga e a Barra de Punaú. É onde fica a Vila dos Corais, das casas de madeira Corais.',
        'Cidade de pescadores, onde fica a Vila dos Corais.', 'lit-parrachos',
        [('lit-perobas', 'Praia de Perobas'), ('lit-parrachos', 'Parrachos'), ('lit-farol-mar', 'Farol no mar'), ('lit-pititinga', 'Pititinga'),
         ('lit-pititinga-corrego', 'Encontro do rio com o mar em Pititinga'), ('lit-pititinga-por-do-sol', 'Pôr do sol em Pititinga'), ('lit-punau', 'Barra de Punaú')],
        [('Parrachos e piscinas naturais', 'Em alto-mar, os recifes formam piscinas de água clara. O passeio depende da tábua de marés e costuma sair de Perobas, praia vizinha, no município de Touros.'),
         ('Pititinga', 'Praia de clima sossegado, onde o rio encontra o mar e o pôr do sol é um programa à parte.'),
         ('Rio Punaú', 'O rio de água escura separa Zumbi de Pititinga e forma a Barra de Punaú no encontro com o mar.')])
