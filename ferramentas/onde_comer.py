# Seção "Onde comer no litoral": só nome, frase e Instagram (executado por gerar_paginas.py).
COMER = {
 'gostoso': ('São Miguel do Gostoso', [
  ('Gostoseria','gostoseria_saomiguel','Cozinha autoral no coração de Gostoso.'),
  ('Bar da Praia','bardapraia1','Pé na areia, de frente para o mar.'),
  ('Nauan Beach Club','nauanbeachclub','Beach club com piscina e clima de verão.'),
  ('Xêpa Drinks','xepadrinks','Drinks e noites animadas no jardim.'),
  ('Borabora Jerivá Restaurante e Bar','boraborajerivabar','Restaurante e bar em Gostoso.'),
  ('Baboon Restaurante','baboon_restaurante','Restaurante em São Miguel do Gostoso.'),
  ('La Pepita','lapepita_smg','Restaurante em São Miguel do Gostoso.')]),
 'maracajau': ('Maracajaú e Parrachos (Maxaranguape)', [
  ('Portal de Maracajaú','portaldemaracajau','Restaurante e ponto de mergulho dos Parrachos.'),
  ('Caçuá Beach Club','cacua_','Beach club em Maracajaú.'),
  ('Buji Bar da Praia','bujibardapraia','Bar de praia em Maracajaú.')]),
 'natal': ('Natal e arredores', [
  ('Camarões','camaroesnatal','O clássico restaurante de frutos do mar de Natal.'),
  ('Restaurante e Bar 21 Jenipabu','21jenipabu','Em frente à praia de Jenipabu.'),
  ('Restaurante Mirante Jenipabu','mirantejenipabu','Vista panorâmica em Santa Rita/Extremoz.')]),
}

def onde_comer(*chaves):
    grupos = ''.join(
        f'<h3>{COMER[c][0]}</h3><ul>' + ''.join(
            f'<li><h4 translate="no">{n}</h4><p>{f}</p><a href="https://www.instagram.com/{u}/" target="_blank" rel="noopener" aria-label="Instagram de {n}">Instagram ▸</a></li>'
            for n, u, f in COMER[c][1]) + '</ul>'
        for c in chaves)
    return ('<section class="cid w" id="onde-comer"><h2><img class="coral" src="/img/coral-casa-rosa.png" alt="">'
            'Onde comer no litoral</h2>' + grupos + '</section>')
