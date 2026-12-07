"""Reinicia · marca grande + SEO  →  index.html del repo.

Toma el JSON-LD del negocio de la versión anterior tal cual y escribe el
FAQPage desde la misma lista que pinta las preguntas.
"""
import html
import json
import os
from urllib.parse import quote
AQUI = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(AQUI) + '/'
viejo = open(os.path.join(AQUI, 'negocio_ld_origen.html'), encoding='utf-8').read()
bloque = viejo.strip()

E = html.escape
BASE = 'https://reinicia.kgstudio.top'
INICIO = ('Inicio', '/')


def ld(obj):
    return '<script type="application/ld+json">\n' + json.dumps(obj, ensure_ascii=False, indent=2) + '\n</script>'


def migas_ld(migas):
    return {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': BASE + u} for i, (n, u) in enumerate(migas)]}


def migas_html(migas):
    partes = [f'<a href="{u}">{n}</a>' for n, u in migas[:-1]] + [f'<span aria-current="page">{migas[-1][0]}</span>']
    return '<nav class="migas mono" aria-label="Ruta">' + ' <i aria-hidden="true">/</i> '.join(partes) + '</nav>'


WAP = 'M12.04 2c-5.46 0-9.9 4.44-9.9 9.9 0 1.75.46 3.45 1.32 4.95L2 22l5.3-1.38c1.45.79 3.08 1.21 4.74 1.21 5.46 0 9.9-4.44 9.9-9.9S17.5 2 12.04 2zm5.8 14.02c-.24.68-1.4 1.3-1.94 1.34-.5.05-1.13.07-1.82-.11-.42-.13-.96-.31-1.65-.61-2.9-1.25-4.8-4.17-4.94-4.37-.15-.2-1.18-1.57-1.18-2.99s.75-2.12 1.01-2.41c.27-.29.58-.36.78-.36.19 0 .39 0 .56.01.18.01.42-.07.66.5.24.58.82 2 .89 2.14.07.15.12.32.02.51-.09.2-.14.32-.27.49-.14.17-.29.37-.41.5-.14.14-.28.29-.12.57.16.28.71 1.17 1.53 1.9 1.05.94 1.94 1.23 2.22 1.37.27.14.43.12.59-.07.16-.2.68-.79.86-1.06.18-.27.36-.22.61-.13.24.09 1.55.73 1.82.86.27.14.45.2.51.31.07.11.07.63-.17 1.31z'
WAI = f'<svg class="wai" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="{WAP}"/></svg>'

def gauge(fondo='#F2EEE8', aguja='#FF5B1F', cls='gauge'):
    return (f'<svg class="{cls}" viewBox="0 5 120 120" aria-hidden="true">'
            f'<path d="M12 90 A48 48 0 0 1 108 90" fill="none" stroke="{fondo}" stroke-width="12" stroke-linecap="round"/>'
            f'<g stroke="{fondo}" stroke-width="6" stroke-linecap="round"><line x1="26" y1="56" x2="33" y2="62"/><line x1="60" y1="34" x2="60" y2="44"/><line x1="94" y1="56" x2="87" y2="62"/></g>'
            f'<line x1="60" y1="90" x2="90" y2="50" stroke="{aguja}" stroke-width="11" stroke-linecap="round"/><circle cx="60" cy="90" r="11" fill="{aguja}"/></svg>')

MSG = 'Hola Kevin, quiero preguntar por el mantenimiento de mi computador o el radio de mi carro.'
def wa(cls, texto, msg=MSG, alt='Escribir por correo', icono=True):
    return (f'<a class="{cls}" data-wa data-alt="{E(alt)}" data-msg="{E(msg)}">'
            f'{WAI if icono else ""}<span data-rotulo>{texto}</span></a>')

def img(src, alt, w, h, cls='', lazy=True, extra=''):
    c = f' class="{cls}"' if cls else ''
    carga = ' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high"'
    return f'<img{c} src="/img/{src}" alt="{E(alt)}" width="{w}" height="{h}"{carga}{extra}>'

def head(kicker, titulo, derecha='', h='h2', idh=''):
    i = f' id="{idh}"' if idh else ''
    return (f'<div class="sec-head"><div><span class="mono o">{kicker}</span><{h} class="k"{i}>{titulo}</{h}></div>'
            f'{f"<div class=sec-head-der>{derecha}</div>" if derecha else ""}</div>')

def flechas(rail, oscuro=False):
    c = ' osc' if oscuro else ''
    return (f'<div class="flechas{c}"><button type="button" class="flecha" data-prev="{rail}" aria-label="Anterior">←</button>'
            f'<button type="button" class="flecha on" data-next="{rail}" aria-label="Siguiente">→</button></div>')

FOTOS = {  # tamaños reales de img/
    'torre-ventilador.jpg': (1400, 933), 'svc-portatil.jpg': (760, 420), 'svc-torre.jpg': (760, 420),
    'svc-software.jpg': (760, 420), 'portatil-abierto.jpg': (1400, 1867),
}
def foto(src, alt, cls='', lazy=True):
    w, h = FOTOS.get(src, (800, 469) if src.startswith('radio-') else (720, 402))
    return img(src, alt, w, h, cls, lazy)


def fcol(t, links):
    return f'<nav aria-label="{t}"><b class="k">{t}</b>' + ''.join(f'<a href="{h}">{l}</a>' for l, h in links) + '</nav>'
pie = f'''<!-- La dirección va escrita tal cual está en la ficha de Google Maps.
     Google compara los dos textos: si no coinciden, no une la ficha con
     esta página. No la "mejores" sin cambiarla también allá. -->
<footer class="pie">
  <div class="wrap">
    <div class="pie-grid">
      <div class="pie-marca"><a class="marca" href="/">{gauge()}<span class="k">Reinicia</span></a>
        <span>Computadores y pantallas, a toda máquina. Un servicio de kgstudio.</span>{wa('wa-txt', 'WhatsApp +57 305 316 7955', alt='Escribir por correo', icono=False)}</div>
      {fcol('Computadores', [('Mantenimiento de portátil', '/mantenimiento-portatil/'), ('Computador de escritorio', '/mantenimiento-computador-escritorio/'), ('Formatear computador', '/formatear-computador/'), ('Jornada del mes', '/#jornada')])}
      {fcol('Radios de carro', [('Formateo de radio', '/radio-android/formateo/'), ('Android Auto y CarPlay', '/radio-android/android-auto-carplay-inalambrico/'), ('Personalizar pantalla', '/radio-android/personalizar-pantalla/'), ('Estilos de pantalla', '/estilos-de-pantalla/'), ('IA Box', '/ia-box/')])}
      {fcol('Guías', [('¿Se puede personalizar mi radio?', '/guias/se-puede-personalizar-el-radio-del-carro/'), ('Radio dice Android 12', '/guias/radio-dice-android-12/'), ('Android Auto inalámbrico', '/guias/android-auto-inalambrico-radio-android/'), ('Portátil se calienta', '/guias/portatil-se-calienta-y-se-apaga/'), ('Cada cuánto mantenimiento', '/guias/cada-cuanto-mantenimiento-computador/')])}
      {fcol('Reinicia', [('Caso Renault Sandero', '/casos/renault-sandero/'), ('Caso Nissan Frontier', '/casos/nissan-frontier/'), ('Zona de servicio', '/#zona'), ('Preguntas', '/#preguntas')])}
    </div>
    <div class="pie-bajo"><span class="foot-nap">kgstudio · Calle 155 #14-80, Bogotá D.C., Colombia</span>
      <span>Un servicio de <a href="https://kgstudio.top" target="_blank" rel="noopener author">Kevin Gonzalez</a>, ingeniero de sistemas</span></div>
  </div>
</footer>'''

flota = f'''<div class="flota">
  <span class="flota-globo">¿Te ayudo? Escríbeme</span>
  {wa('flota-btn', '<span class="sr">WhatsApp</span>', alt='Correo')}
</div>
<div class="barra-movil"><div><b>¿Lento el PC o raro el radio?</b><span>Te respondo por WhatsApp</span></div>{wa('btn', 'Escribir', alt='Correo')}</div>'''

topbar = '<div class="topbar"><div class="wrap topbar-in"><span>Bogotá · norte de la ciudad</span><span>Garantía de 8 días · Precio antes de tocar · WhatsApp <b>+57 305 316 7955</b></span></div></div>'
nav = f'''<header class="nav">
  <div class="wrap nav-in">
    <a class="marca" href="/" aria-label="Reinicia, inicio">{gauge()}<span class="marca-txt"><span class="k">Reinicia</span><span class="mono">Computadores y pantallas</span></span></a>
    <nav class="nav-links" id="menu" aria-label="Secciones">
      <a href="/#computadores">Computadores</a><a href="/#radios">Radios de carro</a><a href="/ia-box/">IA Box</a><a href="/estilos-de-pantalla/">Estilos</a><a href="/#casos">Casos</a><a href="/#guias">Guías</a>
    </nav>
    <div class="nav-der">{wa('btn nav-cta', 'Agenda por WhatsApp', alt='Correo')}
      <button type="button" class="hamb" aria-controls="menu" aria-expanded="false" aria-label="Abrir menú"><i></i><i></i><i></i></button></div>
  </div>
</header>'''

FAVICON = "data:image/svg+xml," + quote("%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 120 120'%3E%3Crect width='120' height='120' rx='26' fill='%23121214'/%3E"
           "%3Cg transform='translate(0 -6)'%3E%3Cpath d='M18 92 A42 42 0 0 1 102 92' fill='none' stroke='%23F2EEE8' stroke-width='12' stroke-linecap='round'/%3E"
           "%3Cline x1='60' y1='92' x2='88' y2='56' stroke='%23FF5B1F' stroke-width='11' stroke-linecap='round'/%3E%3Ccircle cx='60' cy='92' r='11' fill='%23FF5B1F'/%3E%3C/g%3E%3C/svg%3E", safe="%")
