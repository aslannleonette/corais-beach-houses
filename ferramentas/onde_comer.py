# "Onde comer e beber" dentro de cada cidade: só nome, frase e link (executado por gerar_paginas.py).
def _item(nome, frase, url, rotulo):
    return (f'<li><h4 translate="no">{nome}</h4><p>{frase}</p>'
            f'<a href="{url}" target="_blank" rel="noopener">{rotulo} ▸</a></li>')

def _insta(nome, usuario, frase):
    return _item(nome, frase, f'https://www.instagram.com/{usuario}/', 'Instagram')

GOSTOSO = ''.join(_insta(*x) for x in [
  ('Gostoseria','gostoseria_saomiguel','Cozinha autoral no coração de Gostoso.'),
  ('Bar da Praia','bardapraia1','Pé na areia, de frente para o mar.'),
  ('Nauan Beach Club','nauanbeachclub','Beach club com piscina e clima de verão.'),
  ('Xêpa Drinks','xepadrinks','Drinks e noites animadas no jardim.'),
  ('Borabora Jerivá Restaurante e Bar','boraborajerivabar','Restaurante e bar em Gostoso.'),
  ('Baboon Restaurante','baboon_restaurante','Restaurante em São Miguel do Gostoso.'),
  ('La Pepita','lapepita_smg','Restaurante em São Miguel do Gostoso.')])

# Guardados para depois, fora do site:
# Maracajaú: Portal de Maracajaú @portaldemaracajau | Caçuá Beach Club @cacua_ | Buji Bar da Praia @bujibardapraia
# Natal e arredores: Camarões @camaroesnatal | 21 Jenipabu @21jenipabu | Mirante Jenipabu @mirantejenipabu

VOZINHO = _item('Restaurante do Vozinho', 'Em Perobas.',
    'https://www.google.com/maps/search/?api=1&query=Restaurante+do+Vozinho+Touros+RN', 'Ver no mapa')

def comer_bloco(itens):
    return ('<div class="w bloco"><h2>Onde comer e beber</h2>'
            f'<div class="cid" style="padding-bottom:0"><ul style="margin-top:24px">{itens}</ul></div></div>')
