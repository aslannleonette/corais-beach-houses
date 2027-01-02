#!/usr/bin/env python3
"""Gera todas as subpáginas, sitemap.xml e robots.txt a partir do index.html
(mesmo CSS, cabeçalho, rodapé e galeria). Rodar de novo sempre que o index.html mudar:
    python3 ferramentas/gerar_paginas.py
O conteúdo do Litoral fica em ferramentas/litoral.html."""
import re, json, html, pathlib

R = pathlib.Path(__file__).resolve().parent.parent
S = (R / 'index.html').read_text(encoding='utf-8')
SITE = 'https://corais.leonette.eng.br'
ZAP = 'https://wa.me/5584994610913?text='

def um(rx, texto=S):
    m = re.search(rx, texto, re.S)
    assert m, rx
    return m.group(0)

ESTILOS = '\n'.join(re.findall(r'<style>.*?</style>', S, re.S)).replace('url(img/', 'url(/img/')
TEMA = um(r"<script>try\{if\(localStorage\.getItem\('tema'\).*?</script>")
FONTE = um(r'<link href="https://fonts\.googleapis[^>]*>')
CABECALHO = um(r'<header .*?</header>')
RODAPE = um(r'<footer>.*?</footer>')
ZAPF = um(r'<a class="zap".*?</a>')
TOPO = um(r'<a class="topo".*?</a>')
GALERIA = um(r'<dialog id="g".*?</dialog>')
JS = um(r'<script>\s*const GAL=.*?</script>')
JS_TEMA = JS[JS.index("const bt=document.getElementById('tema')"):JS.index('// Terrenos')]
JS_GAL = JS_TEMA.replace('img/${', '/img/${').replace('src="img/', 'src="/img/')
MENU = um(r"<script>\(\(\)=>\{const b=document\.getElementById\('menu'\).*?</script>")

def raiz(h):
    """Caminhos a partir da raiz, para funcionar dentro das pastas."""
    h = h.replace('src="img/', 'src="/img/')
    for a in ('corais', 'casas', 'projetos', 'investimentos', 'contato', 'inicio'):
        h = h.replace(f'href="#{a}"', f'href="/#{a}"')
    for a, p in (('litoral', 'litoral'), ('casa', 'casa-corais'), ('chales', 'chales-corais'), ('flats', 'flats-corais')):
        h = h.replace(f'href="#{a}"', f'href="/{p}/"')
    return h

VOLTA = ('<a class="volta w" href="/"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M19 12H5M11 6l-6 6 6 6"/></svg>Voltar</a>')

ALT = json.loads((R / 'ferramentas' / 'alts.json').read_text(encoding='utf-8'))

def alts(doc):
    """alt descritivo em todas as fotos (ferramentas/alts.json)."""
    def troca(m):
        n = re.search(r'src="/?img/([\w-]+)\.webp"', m.group(0))
        if n and n.group(1) in ALT:
            return re.sub(r'alt="[^"]*"', lambda _: f'alt="{ALT[n.group(1)]}"', m.group(0))
        return m.group(0)
    return re.sub(r'<img [^>]*>', troca, doc)

def pagina(pasta, titulo, desc, capa, corpo, gal, zap, credito=''):
    url = f'{SITE}/{pasta}/'
    t, d = html.escape(titulo, True), html.escape(desc, True)
    cab = raiz(CABECALHO)
    topo = TOPO.replace('src="img/', 'src="/img/').replace('href="#inicio"', 'href="#inicio"')
    zapf = re.sub(r'href="[^"]*"', f'href="{ZAP}{zap}"', ZAPF, count=1)
    doc = f'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{t}</title>
<meta name="description" content="{d}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Corais Beach Houses">
<meta property="og:locale" content="pt_BR">
<meta property="og:title" content="{t}">
<meta property="og:description" content="{d}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/img/{capa}.webp">
<link rel="icon" href="/img/favicon.png">
{FONTE}
{TEMA}
{ESTILOS}
<style>.pg-casa .tit h1{{font-size:clamp(38px,6vw,76px)}}.ficha{{margin-top:34px}}.ficha li{{list-style:none}}.capa-pg img{{display:block}}.bloco h2{{font-size:clamp(26px,3.6vw,40px);margin:54px 0 0}}.bloco>p{{color:var(--mu);max-width:65ch;margin-top:18px}}.fotos .plan{{grid-column:1/-1;margin-top:24px}}.fotos .plan img{{aspect-ratio:auto;object-fit:contain;max-height:820px}}.fim .btn{{margin-top:22px}}.mais a{{color:var(--ac);text-decoration:underline;text-underline-offset:3px;display:inline-block;padding:6px 18px 6px 0}}footer .credito{{width:100%;font-size:11px;line-height:1.7}}@media(max-width:700px){{.facts div{{padding:16px 8px 16px 0}}.facts b{{font-size:23px}}}}</style>
</head>
<body class="pg-casa">
{cab}
<main>
{VOLTA}
{corpo}
</main>
{raiz(RODAPE).replace('</div></footer>', (f'<p class="credito">{credito}</p>' if credito else '') + '</div></footer>')}
{zapf}
{topo}
{GALERIA}
<script>
const GAL={json.dumps(gal, ensure_ascii=False)};
{JS_GAL}const tp=document.querySelector('.topo');addEventListener('scroll',()=>tp.hidden=scrollY<700,{{passive:true}});
</script>
<script src="/i18n-paginas.js"></script>
<script src="/i18n.js?v=2"></script>
{MENU}
</body>
</html>
'''
    doc = alts(doc)
    (R / pasta).mkdir(exist_ok=True)
    (R / pasta / 'index.html').write_text(doc, encoding='utf-8')

def casa(pasta, chave, nome, titulo, desc, capa, texto, ficha, fotos, planta, alt_planta):
    itens = [[n, a] for n, a in fotos] + [[planta, 'Planta baixa']]
    figs = ''.join(
        f'<button type="button" data-g="{chave}" data-i="{i}" aria-label="Ampliar: {a}"><img src="/img/{n}.webp" alt="{a}" loading="lazy"><span>{a}</span></button>'
        for i, (n, a) in enumerate(fotos))
    figs += (f'<button type="button" class="plan" data-g="{chave}" data-i="{len(fotos)}" aria-label="Ampliar: Planta baixa">'
             f'<img src="/plantas/{planta}.svg" alt="{alt_planta}" loading="lazy"><span>Planta baixa</span></button>')
    fatos = ''.join(f'<div><b>{b}</b><span>{s}</span></div>' for b, s in ficha)
    zap = 'Ol%C3%A1!%20Quero%20saber%20mais%20sobre%20' + {'casa': 'a%20Casa%20Corais.', 'chales': 'os%20Chal%C3%A9s%20Corais.', 'flats': 'os%20Flats%20Corais.'}[chave]
    corpo = f'''<div class="w tit"><h1>{nome} <img class="coral selo-t" src="/img/coral-{chave}-rosa.png" alt=""></h1></div>
<figure class="w capa-pg"><img src="/img/{capa}.webp" alt="{nome}, fachada" fetchpriority="high"></figure>
<div class="w bloco"><p>{texto}</p>
<h2>Ficha técnica</h2></div>
<div class="w ficha"><div class="facts">{fatos}</div></div>
<div class="w bloco"><h2>Galeria</h2><div class="fotos">{figs}</div></div>
<div class="w bloco"><p class="mais"><a href="/como-funciona/">Como funciona, do projeto à entrega ▸</a><a href="/perguntas-frequentes/">Perguntas frequentes ▸</a></p></div>
<div class="w fim"><p>Tem interesse em conhecer o nosso estilo? Vem falar com a Corais.</p><a class="btn" href="{ZAP}{zap}" target="_blank" rel="noopener"><img src="/img/coral-sub-branco.png" alt="">Falar no WhatsApp</a></div>'''
    pagina(pasta, titulo, desc, capa, corpo, {chave: [nome, itens]}, zap)

casa('casa-corais', 'casa', 'Casa Corais',
     'Casa Corais — Casa de madeira de 3 quartos com varanda | Corais Beach Houses',
     'A Casa Corais é uma casa térrea de madeira de eucalipto sobre palafitas: 137,3 m² internos, 3 quartos, sala e cozinha integradas de 53 m² e varanda de 35,7 m². Projeto, fabricação e montagem no litoral do RN.',
     'fachada',
     'Casa térrea de madeira de eucalipto sobre palafitas, com 3 quartos (suíte master, suíte e quarto), sala e cozinha integradas e uma varanda que abre a casa para o jardim. Projeto, fabricação e montagem no litoral do Rio Grande do Norte.',
     [('182,7 m²', 'módulo (12,14 × 15,14 m)'), ('137,27 m²', 'área interna'), ('35,70 m²', 'varanda'), ('53 m²', 'sala e cozinha'),
      ('3', 'quartos (suíte master, suíte e quarto)'), ('Eucalipto', 'sobre palafitas')],
     [('fachada', 'Fachada frontal'), ('externa', 'Casa entre coqueiros'), ('sala', 'Cozinha e sala'), ('suite', 'Suíte master'),
      ('quarto', 'Quarto de casal'), ('banho', 'Banheiro'), ('varanda', 'Varanda com rede'), ('aerea', 'Vista aérea'), ('noite', 'Casa à noite')],
     'casa-planta', 'Planta baixa da Casa Corais')

casa('chales-corais', 'chales', 'Chalés Corais',
     'Chalés Corais — 4 chalés com suíte, closet e varanda | Corais Beach Houses',
     'Os Chalés Corais são quatro chalés em um bloco, cada um com suíte, closet, banheiro e varanda com escada própria. Casas de madeira sob medida no litoral do Rio Grande do Norte.',
     'chales-foto',
     'Quatro chalés reunidos em um só bloco. Cada um tem suíte, closet, banheiro e varanda com escada própria. Casas de madeira sob medida no litoral do Rio Grande do Norte.',
     [('4', 'chalés com suíte'), ('182,7 m²', 'módulo'), ('113,1 m²', 'área interna total'), ('69,6 m²', 'varandas')],
     [('chales-foto', 'Frente'), ('chales-fundos', 'Lateral')], 'chales-planta', 'Planta baixa dos Chalés')

casa('flats-corais', 'flats', 'Flats Corais',
     'Flats Corais — 2 flats geminados com 2 suítes | Corais Beach Houses',
     'Os Flats Corais são dois flats geminados, cada um com 2 suítes, sala com cozinha e varanda própria. Para morar, veranear ou investir no litoral do Rio Grande do Norte.',
     'flats-foto',
     'Dois flats geminados, cada um com 2 suítes, sala com cozinha e a própria varanda. Para morar, veranear ou investir no litoral do Rio Grande do Norte.',
     [('2', 'flats geminados'), ('2', 'suítes em cada flat'), ('182,7 m²', 'módulo'), ('147,5 m²', 'área interna'), ('35,2 m²', 'varandas')],
     [('flats-foto', 'Frente'), ('flats-fundos', 'Fundos')], 'flats-planta', 'Planta baixa dos Flats')

LIT = (R / 'ferramentas' / 'litoral.html').read_text(encoding='utf-8')
GAL_HOME = json.loads(um(r'const GAL=(\{.*?\});\n').split('=', 1)[1].rstrip().rstrip(';'))
capa_lit = 'lit-tourinhos'
exec((R / 'ferramentas' / 'onde_comer.py').read_text(encoding='utf-8'))
corpo = LIT.replace('<h1>Litoral</h1>', '<h1>O Litoral</h1>').replace('src="img/', 'src="/img/')
corpo = corpo.replace('</p></div><section class="cid w">',
    f'</p></div>\n<figure class="w capa-pg"><img src="/img/lit-parrachos.webp" alt="Parrachos" fetchpriority="high"></figure><section class="cid w">', 1)
corpo = re.sub(r'(<h3>Onde comer e passear à noite</h3><ul>.*?)</ul>', lambda m: m.group(1).replace('Onde comer e passear à noite', 'Onde comer e beber') + GOSTOSO + '</ul>', corpo, count=1, flags=re.S)
corpo = corpo.replace('<h3>Onde comer</h3>', '<h3>Onde comer e beber</h3>', 1)
assert 'gostoseria' in corpo
pagina('litoral', 'O Litoral — São Miguel do Gostoso, Touros e Rio do Fogo | Corais Beach Houses',
       'Conheça o litoral onde ficam as casas Corais: São Miguel do Gostoso, Touros e Rio do Fogo, no Rio Grande do Norte. Praias, faróis, parrachos, lagoas e pores do sol.',
       'lit-parrachos', corpo, {k: GAL_HOME[k] for k in ('gostoso', 'touros', 'riofogo')},
       'Ol%C3%A1!%20Quero%20conhecer%20as%20casas%20Corais.',
       credito='Fotos do litoral: Allysson Sousa (CC BY 4.0), Otávio Nogueira (CC BY 2.0), Jcornelius (CC BY-SA 4.0), Vitoria Tavares (CC BY-SA 4.0), Patricialaraia (CC BY-SA 4.0), Fabiogurgelamaral (CC BY-SA 3.0), Molina.73 (CC BY-SA 4.0), Rosanetur (CC BY 2.0), JOPLFM (CC BY-SA 4.0), Túllio F (CC BY-SA 4.0) e Carla Belke (CC BY-SA 4.0), via Wikimedia Commons. Foto dos Parrachos: Aslann Leonette.')

exec((R / 'ferramentas' / 'extras.py').read_text(encoding='utf-8'))

urls = [('', '1.0', True), ('casa-corais/', '0.9', False), ('chales-corais/', '0.9', False), ('flats-corais/', '0.9', False), ('litoral/', '0.8', False),
        ('como-funciona/', '0.8', False), ('perguntas-frequentes/', '0.7', False), ('sao-miguel-do-gostoso/', '0.8', False), ('touros/', '0.8', False), ('rio-do-fogo/', '0.8', False)]
(R / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(
    f'  <url><loc>{SITE}/{p}</loc>' + ('<changefreq>weekly</changefreq>' if w else '') + f'<priority>{pr}</priority></url>\n' for p, pr, w in urls) + '</urlset>\n', encoding='utf-8')
(R / 'robots.txt').write_text(f'User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n', encoding='utf-8')
(R / 'index.html').write_text(alts(S), encoding='utf-8')
print('ok')
