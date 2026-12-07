"""Páginas internas de Reinicia: servicios, catálogo, IA Box, casos y guías.

Comparte cabecera, menú, pie y botones con la página de inicio (sitio_comun)
y reutiliza los textos de inicio.py para que no se desincronicen.
Uso: python paginas.py   (regenera también index.html)
"""
from hashlib import sha256

import inicio as A
from sitio_comun import *

HOY = '2026-12-07'
FIRMA = f'<a href="https://kgstudio.top/#kevin" rel="author">Kevin Gonzalez</a> · ingeniero de sistemas · <time datetime="{HOY}">7 dic 2026</time>'
FICHAS = {'/': (A.TITLE, A.DESC, [ruta_foto('estilo-grafito.jpg'), ruta_foto('torre-ventilador.jpg')])}


def recurso_versionado(ruta):
    version = sha256(Path(REPO, ruta.lstrip('/')).read_bytes()).hexdigest()[:12]
    return f'{ruta}?v={version}'


def documento(url, titulo, desc, cuerpo, migas, entidad, *, mensaje, imagenes, imagen_alt, tipo='website', detalle=False):
    assert len(desc) <= 160, (url, len(desc))
    assert len(titulo) <= 70, (url, len(titulo))
    canonica = BASE + url
    recursos = ('/styles.css', '/main.js')
    css, js = (recurso_versionado(ruta) for ruta in recursos) if url.startswith('/casos/') else recursos
    imagenes_publicas = [ruta_foto(src, detalle=detalle) for src in imagenes]
    FICHAS[url] = (titulo, desc, imagenes_publicas)
    migas_obj = {'@id': canonica + '#migas', **migas_ld(migas)}
    pagina = {'@type': 'WebPage', '@id': canonica + '#pagina', 'url': canonica,
              'name': titulo, 'description': desc, 'inLanguage': 'es-CO',
              'isPartOf': SITIO, 'publisher': NEGOCIO, 'breadcrumb': {'@id': migas_obj['@id']},
              'primaryImageOfPage': {'@type': 'ImageObject', 'contentUrl': BASE + imagenes_publicas[0]},
              'mainEntity': {'@id': entidad['@id']}}
    lds = ld({'@context': 'https://schema.org', '@graph': [migas_obj, pagina, entidad]})
    return f'''<!DOCTYPE html>
<html lang="es-CO">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">
<title>{E(titulo)}</title>
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{BASE}{url}">
<meta name="author" content="Kevin Gonzalez">
<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">
<meta name="geo.region" content="CO-DC">
<meta name="geo.placename" content="Bogotá">
<meta property="og:type" content="{tipo}">
<meta property="og:url" content="{BASE}{url}">
<meta property="og:site_name" content="Reinicia · kgstudio">
<meta property="og:title" content="{E(titulo)}">
<meta property="og:description" content="{E(desc)}">
{portada_social(imagenes[0], imagen_alt, detalle=detalle)}
<meta property="og:locale" content="es_CO">
<meta name="theme-color" content="#121214">
<link rel="icon" href="{FAVICON}">
{FUENTES}
<link rel="stylesheet" href="{css}">
{lds}
</head>
<body class="interna">

<a class="skip" href="#contenido">Ir al contenido</a>
{ICONOS}
{topbar}
{nav}

<main id="contenido">
{cuerpo}
{A.cta}
</main>

{pie}
{flota}

<script src="/datos.js" defer></script>
<script src="{js}" defer></script>
</body>
</html>
'''.replace(f'data-msg="{E(MSG)}"', f'data-msg="{E(mensaje)}"')


def pag_hero(migas, kicker, h1, lead, chips, boton, foto_html, nota='Te digo el valor antes de tocarlo.', *, pie_foto=''):
    leyenda = f'<figcaption>{pie_foto}</figcaption>' if pie_foto else ''
    return f'''<section class="pag-hero">
  <div class="wrap">
    {migas_html(migas)}
    <div class="pag-hero-grid">
      <div>
        <span class="mono o">{kicker}</span>
        <h1 class="k">{h1}</h1>
        <p class="pag-lead">{lead}</p>
        <div class="chips">{"".join(f'<span class="chip">{c}</span>' for c in chips)}</div>
        <div class="ctas">{boton}<span class="pag-nota">{nota}</span></div>
      </div>
      <figure class="pag-foto">{foto_html}{leyenda}</figure>
    </div>
  </div>
</section>'''


def bloque_lista(kicker, titulo, items, oscuro=False, intro=''):
    c = ' oscuro' if oscuro else ''
    i = f'<p class="sec-lead">{intro}</p>' if intro else ''
    return f'''<section class="sec{c}">
  <div class="wrap">{head(kicker, titulo)}{i}
    <ul class="checks checks-grande">{"".join(f"<li>{x}</li>" for x in items)}</ul>
  </div>
</section>'''


def bloque_pasos(titulo, pasos):
    return f'''<section class="sec oscuro">
  <div class="wrap">{head('Cómo va', titulo)}
    <ol class="pasos-mini">{"".join(f'<li><b class="k">{t}</b><span>{d}</span></li>' for t, d in pasos)}</ol>
  </div>
</section>'''


def bloque_faq(preguntas):
    qa = ''.join(f'<details class="qa"{" open" if i == 0 else ""}><summary><h3 class="k">{q}</h3><span class="qa-signo" aria-hidden="true"></span></summary><p>{a}</p></details>'
                 for i, (q, a) in enumerate(preguntas))
    return f'''<section class="sec">
  <div class="wrap faq">
    <div><span class="mono o">Preguntas</span><h2 class="k">Antes de escribirme.</h2></div>
    <div>{qa}</div>
  </div>
</section>'''


def bloque_mas(titulo, enlaces):
    tarjetas = ''.join(f'<a class="mas-card" href="{u}"><span class="mono">{k}</span><b class="k">{t}</b><span class="o">Ver →</span></a>'
                       for k, t, u in enlaces)
    return f'''<section class="sec arena">
  <div class="wrap">{head('Sigue viendo', titulo)}
    <div class="mas-grid">{tarjetas}</div>
  </div>
</section>'''


def servicio_ld(url, nombre, desc, tipo):
    return {'@type': 'Service', '@id': BASE + url + '#servicio', 'name': nombre,
            'serviceType': tipo, 'description': desc, 'url': BASE + url, 'provider': NEGOCIO,
            'areaServed': COBERTURA, 'availableLanguage': 'es'}


SERV_PC = [('Computador', 'Mantenimiento de portátil', '/mantenimiento-portatil/'),
           ('Computador', 'Computador de escritorio', '/mantenimiento-computador-escritorio/'),
           ('Computador', 'Formatear computador', '/formatear-computador/')]
SERV_RAD = [('Radio', 'Formateo de radio Android', '/radio-android/formateo/'),
            ('Radio', 'Android Auto y CarPlay inalámbrico', '/radio-android/android-auto-carplay-inalambrico/'),
            ('Radio', 'Personalizar la pantalla', '/radio-android/personalizar-pantalla/'),
            ('Radio', 'IA Box en el CarPlay de fábrica', '/ia-box/')]
PAGINAS = {}

# ── Computadores ───────────────────────────────────────────────────────
PC_EXTRA = {
    'portatil': dict(
        url='/mantenimiento-portatil/', titulo='Mantenimiento de portátil en Bogotá | Reinicia',
        desc='Mantenimiento de portátil en Bogotá: limpieza interna, pasta térmica nueva y Windows optimizado. Garantía de 8 días y el precio antes de tocarlo.',
        h1='Mantenimiento de portátil en Bogotá', kicker='Computadores · portátil',
        senales=['Se calienta y quema por debajo', 'El ventilador suena más que antes', 'Se apaga solo cuando lo exiges',
                 'Se demora en arrancar', 'Se pega con dos programas abiertos', 'Hace años no lo abren'],
        faq=[A.FAQ[2][1:],
             ('¿Cuánto se demora?', 'Entre 40 y 60 minutos para la mayoría de portátiles. Si el equipo es difícil de abrir te lo digo antes.'),
             A.FAQ[9][1:],
             ('¿Qué garantía tiene?', 'Ocho días. Si algo de lo que hice falla en ese tiempo, lo reviso sin costo.')]),
    'escritorio': dict(
        url='/mantenimiento-computador-escritorio/', titulo='Mantenimiento de computador de escritorio en Bogotá | Reinicia',
        desc='Mantenimiento de torre o computador de escritorio en Bogotá: limpieza de ventiladores y fuente, pasta térmica y sistema al día. Precio antes de tocarlo.',
        h1='Mantenimiento de computador de escritorio', kicker='Computadores · torre',
        senales=['Suena como avión', 'Se apaga o se reinicia solo', 'Mucho polvo en las rejillas',
                 'La tarjeta de video se calienta en juegos', 'Va lento aunque tenga buen procesador', 'Un ventilador hace ruido'],
        faq=[('¿Lo tengo que llevar?', 'Lo hacemos en tu conjunto o lo traes al norte de Bogotá. Escríbeme y cuadramos.'),
             ('¿Limpian la tarjeta de video?', 'Sí: ventiladores y disipador por fuera. Si hace falta abrirla para cambiarle pasta, te lo digo antes con el valor.'),
             ('¿Cuánto se demora?', 'Entre 40 y 60 minutos. Una torre con mucho polvo puede tomar un poco más.'),
             ('¿Qué garantía tiene?', 'Ocho días. Si algo de lo que hice falla en ese tiempo, lo reviso sin costo.')]),
    'software': dict(
        url='/formatear-computador/', titulo='Formatear computador en Bogotá, con respaldo | Reinicia',
        desc='Formateo de computador en Bogotá con respaldo de tus archivos, o limpieza solo de software sin abrir el equipo. Windows, drivers y precio antes de tocarlo.',
        h1='Formatear computador en Bogotá, con respaldo', kicker='Computadores · solo software',
        senales=['Va lento pero no se calienta', 'Barras y programas que no instalaste', 'Ventanas de publicidad',
                 'El disco siempre está lleno', 'Windows no actualiza', 'Lo quieres como nuevo para venderlo o regalarlo'],
        faq=[A.FAQ[2][1:],
             ('¿Siempre hay que formatear?', 'No. Muchas veces basta con limpiar el sistema sin borrar nada. Formateo solo si de verdad hace falta y tú estás de acuerdo.'),
             ('¿Me instalan los programas?', 'Te dejo Windows, drivers y lo básico. Si necesitas programas específicos, dime cuáles y te digo cómo los dejamos.'),
             ('¿Cuánto se demora?', 'Entre 30 y 40 minutos la limpieza; un formateo con respaldo toma más, según cuántos archivos tengas.')]),
}
PC_PASOS = [('Me escribes', 'Qué equipo es y qué le pasa.'), ('Te digo el valor', 'Antes de tocarlo, sin sorpresas.'),
            ('Lo hago', 'En tu conjunto o en el norte de Bogotá.'), ('Te lo entrego', 'Con informe de lo que encontré y garantía de 8 días.')]

for k, t, src, alt, chips, h3, p, lista, msg in A.PCS:
    x = PC_EXTRA[k]
    migas = [INICIO, ('Computadores', '/#computadores'), (t, x['url'])]
    cuerpo = '\n'.join([
        pag_hero(migas, x['kicker'], x['h1'], p, chips, wa('btn btn-lg', 'Pedir por WhatsApp', msg, alt='Pedir por correo'), foto(src, alt, lazy=False, sizes=FOTO_COLUMNA)),
        bloque_lista('Señales', '¿Te suena alguna?', x['senales']),
        bloque_lista('Qué incluye', h3, lista, intro='Todo esto entra en el servicio. Si encuentro algo más, te lo digo y tú decides.'),
        bloque_pasos('Cuatro pasos.', PC_PASOS),
        bloque_faq(x['faq']),
        bloque_mas('Otros servicios', [s for s in SERV_PC if s[2] != x['url']] + [SERV_RAD[0]]),
    ])
    PAGINAS[x['url']] = documento(x['url'], x['titulo'], x['desc'], cuerpo, migas,
                                  servicio_ld(x['url'], x['h1'], x['desc'], 'Mantenimiento de computadores'),
                                  mensaje=msg, imagenes=[src], imagen_alt=alt)

# ── Radios ─────────────────────────────────────────────────────────────
RADIOS = [
    dict(url='/radio-android/formateo/', nombre='Formateo de radio Android',
         titulo='Formateo de radio Android de carro en Bogotá | Reinicia',
         desc='Formateo de radio Android de carro en Bogotá: vuelve a fábrica con respaldo, sin perder el volante, la cámara ni el canbus. Sin desmontar el radio.',
         h1='Formateo de radio Android de carro', kicker='Radio del carro · formateo',
         lead='Para el radio que se queda en el logo, se reinicia solo o va lentísimo. Lo vuelvo a fábrica con respaldo y lo dejo configurado para tu carro.',
         chips=['Sin desmontar', 'Respaldo antes', 'Garantía 8 días'], src='radio-frontier-antes.jpg',
         alt='Radio Android de carro con la pantalla de fábrica', msg=A.RAD[0][4],
         senales=['Se queda pegado en el logo', 'Se reinicia solo mientras manejas', 'Las apps se cierran',
                  'Tarda mucho en arrancar', 'Alguien le instaló cosas y quedó raro', 'Perdiste el volante o la cámara después de una actualización'],
         incluye=['Respaldo de la configuración del carro antes de tocar', 'Restablecimiento de fábrica', 'Canbus, volante y cámara de reversa otra vez configurados',
                  'Idioma, hora y tamaño de letra', 'Las apps que sí usas', 'Prueba contigo en el carro'],
         faq=[('¿Pierdo el volante o la cámara?', 'No, si se hace con cuidado. Antes de formatear anoto y respaldo la configuración del carro (canbus, volante, cámara) y la dejo igual después.'),
              ('¿Hay que desmontar el radio?', 'No. Lo hago desde la pantalla, en el parqueadero.'),
              ('¿Y si el radio no prende para nada?', 'Ahí hay que mirarlo primero. Te digo si se puede recuperar antes de cobrarte.')]),
    dict(url='/radio-android/android-auto-carplay-inalambrico/', nombre='Android Auto y CarPlay inalámbrico',
         titulo='Android Auto y CarPlay inalámbricos en Bogotá | Reinicia',
         desc='Activo Android Auto y CarPlay inalámbrico en el radio Android de tu carro, en Bogotá. Te digo antes si tu radio y tu celular son compatibles.',
         h1='Android Auto y CarPlay inalámbrico en tu radio', kicker='Radio del carro · conexión',
         lead='Que el celular se conecte solo al subirte, sin cable. En la mayoría de radios Android la app ya está: falta activarla y configurarla bien.',
         chips=['Sin desmontar', 'Compatibilidad antes', 'Garantía 8 días'], src='radio-frontier-despues.jpg',
         alt='Radio Android con Android Auto inalámbrico y mapa', msg=A.RAD[1][4],
         senales=['Android 11 o más nuevo en el celular, para Android Auto sin cable', 'Un iPhone compatible y un radio que admita CarPlay, si usas iPhone',
                  'Wi-Fi de 5 GHz en el radio', 'Una app de conexión en el radio (ZLINK, CarbitLink u otra)'],
         incluye=['Reviso que tu radio y tu celular sean compatibles', 'Configuro la app de conexión', 'Emparejo tu celular (y el de quien maneje contigo)',
                  'Pruebo llamada, mapa y música', 'Que reconecte solo al encender el carro', 'Te explico qué hacer si un día no conecta'],
         faq=[A.FAQ[1][1:],
              ('¿Funciona con iPhone y con Android?', 'Sí: CarPlay para iPhone y Android Auto para Android, si el radio trae las dos opciones.'),
              ('¿Hay que desmontar el radio?', 'No. Se hace desde la pantalla.')]),
    dict(url='/radio-android/personalizar-pantalla/', nombre='Personalizar la pantalla del radio',
         titulo='Personalizar radio Android de carro en Bogotá | Reinicia',
         desc='Pantalla de inicio nueva para tu radio Android: el logo de tu carro, letra grande y en español. Escoge entre 11 estilos. Bogotá, sin desmontar.',
         h1='Personalizar la pantalla del radio Android', kicker='Radio del carro · personalización',
         lead='Un inicio hecho para tu carro: hora grande, accesos a lo que sí usas y todo en español. Si tu radio lo permite, también el logo al encender.',
         chips=['11 estilos', 'Logo de tu carro', 'Sin desmontar'], src='radio-sandero-despues.jpg',
         alt='Pantalla de inicio personalizada en un radio Android de Renault Sandero', msg=A.RAD[2][4],
         senales=['Escoges un estilo del catálogo', 'Tu logo al encender el radio', 'Hora y velocidad grandes',
                  'Accesos a mapa, música y teléfono', 'Letra grande y en español', 'Fondo con tu carro o tus colores'],
         incluye=['Revisión de lo que tu radio sí puede mostrar', 'Pantalla de inicio instalada y configurada', 'Logo de arranque, si tu radio lo permite',
                  'Apps ordenadas a tu gusto', 'Prueba contigo en el carro', 'Respaldo por si quieres volver a como estaba'],
         faq=[('¿Puedo escoger el diseño?', 'Sí. Mira el catálogo de estilos y dime cuál te gusta. Lo adapto a lo que tu radio puede mostrar.'),
              ('¿Se pone más lento el radio?', 'No debería. Si tu radio es de pocos recursos te recomiendo un estilo liviano.'),
              ('¿Puedo volver al de antes?', 'Sí. Dejo cómo regresar a la pantalla original.')]),
]
AVISO_GUIA = f'''<div class="sec sec-aviso"><div class="wrap">
  <a class="aviso-guia card" href="/guias/se-puede-personalizar-el-radio-del-carro/">
    <span class="mono o">Antes de pedirlo</span>
    <b class="k">¿Tu radio se puede personalizar?</b>
    <span>Depende de si es Android o el radio nativo del carro. Te lo explico en una guía corta.</span>
    <span class="o">Leer la guía →</span>
  </a>
</div></div>
'''

for r in RADIOS:
    migas = [INICIO, ('Radios de carro', '/#radios'), (r['nombre'], r['url'])]
    extra = ''
    if 'personalizar' in r['url']:
        extra = AVISO_GUIA + f'''<section class="sec arena"><div class="wrap">{head('Catálogo', 'Escoge un estilo.')}
  <div class="galeria galeria-mini">{"".join(f'<figure>{foto("estilo-" + f + ".jpg", "Estilo " + n)}<figcaption class="k">{n}</figcaption></figure>' for f, n in A.EST[:4])}</div>
  <p><a class="btn" href="/estilos-de-pantalla/">Ver los 11 estilos</a></p></div></section>'''
    cuerpo = '\n'.join(x for x in [
        pag_hero(migas, r['kicker'], r['h1'], r['lead'], r['chips'], wa('btn btn-lg', 'Pedir por WhatsApp', r['msg'], alt='Pedir por correo'), foto(r['src'], r['alt'], 'captura', lazy=False, sizes=FOTO_COLUMNA)),
        bloque_lista('Lo que necesitas' if 'inalambrico' in r['url'] else ('Lo que te queda' if 'personalizar' in r['url'] else 'Señales'),
                     'Antes de empezar.' if 'inalambrico' in r['url'] else ('Así queda.' if 'personalizar' in r['url'] else '¿Te suena alguna?'), r['senales']),
        extra,
        bloque_lista('Qué incluye', 'Lo que hago.', r['incluye']),
        bloque_pasos('Cuatro pasos.', [('Me escribes', 'Marca del carro y qué tiene el radio.'), ('Te digo si se puede', 'Y cuánto vale, antes de tocarlo.'),
                                       ('Lo hago en el parqueadero', 'Sin desmontar el radio.'), ('Probamos juntos', 'Y queda con garantía de 8 días.')]),
        bloque_faq(r['faq']),
        bloque_mas('Otros servicios de radio', [s for s in SERV_RAD if s[2] != r['url']] + [('Casos', 'Caso Renault Sandero', '/casos/renault-sandero/')]),
    ] if x)
    PAGINAS[r['url']] = documento(r['url'], r['titulo'], r['desc'], cuerpo, migas,
                                  servicio_ld(r['url'], r['nombre'], r['desc'], 'Configuración de radios Android de carro'),
                                  mensaje=r['msg'], imagenes=[r['src']], imagen_alt=r['alt'])

# ── IA Box ─────────────────────────────────────────────────────────────
u = '/ia-box/'
migas = [INICIO, ('Radios de carro', '/#radios'), ('IA Box', u)]
msg = A.RAD[3][4]
ia_foto = 'ia-box.jpg'
ia_alt = 'Ilustración de una IA Box conectada al puerto USB del tablero de un carro'
desc = 'Configuro tu IA Box para usar apps en la pantalla de fábrica de tu carro en Bogotá. Tú compras la caja. Reviso la compatibilidad contigo.'
cuerpo = '\n'.join([
    pag_hero(migas, 'Radio del carro · IA Box', 'IA Box: YouTube y apps en la pantalla de tu carro',
             'Una IA Box compatible te permite usar apps Android en la pantalla de fábrica. Tú compras la caja donde quieras y yo la configuro.',
             ['Tú la compras', 'Yo la configuro', 'Sin tocar el radio'], wa('btn btn-lg', 'Configurar mi IA Box', msg, alt='Pedir por correo'),
             foto(ia_foto, ia_alt, lazy=False, sizes=FOTO_COLUMNA),
             nota='Antes de comprarla te digo si sirve en tu carro.', pie_foto='Imagen ilustrativa generada con IA.'),
    f'''<section class="sec"><div class="wrap ia-explica">
  {head('Qué es', 'Un Android que se conecta por el USB.')}
  <div class="ia-cols">
    <p>La IA Box (también la venden como <i>AI Box</i> o <i>CarPlay AI Box</i>) es un adaptador pequeño que va en el puerto USB donde hoy conectas el celular para CarPlay o Android Auto. Si la caja es compatible, ves su pantalla Android en el radio.</p>
    <p>Las apps disponibles dependen de la caja. Puedes usar mapas y música. Si admite YouTube o Netflix, usa el video solo con el carro parqueado.</p>
  </div>
</div></section>''',
    bloque_lista('Antes de comprarla', '¿Sirve en tu carro?', [
        'Revisa qué exige la caja. Según el modelo, puede necesitar CarPlay o Android Auto con cable de fábrica', 'Si solo trae Bluetooth, no sirve',
        'Para las apps que usan internet, comparte datos desde tu celular o usa una SIM si la caja la admite', 'Mándame la marca, modelo y año y te digo si es compatible'],
        oscuro=True),
    bloque_lista('Qué hago', 'Te la dejo andando.', [
        'Reviso que tu carro sea compatible', 'La conecto y la actualizo', 'Tu cuenta de Google y las apps que quieras',
        'Internet desde tu celular, que conecte solo', 'Idioma, pantalla y sonido ajustados', 'Te explico cómo usarla y cómo quitarla']),
    bloque_faq([
        ('¿Ustedes venden la IA Box?', 'No. Tú la compras donde prefieras y yo la configuro. Si no sabes cuál comprar, escríbeme antes y te digo qué revisar según tu carro.'),
        ('¿Puedo ver videos mientras manejo?', 'Usa el video solo con el carro parqueado. Para el recorrido, deja listo el mapa o la música antes de salir.'),
        ('¿Le hace algo al radio de fábrica?', 'No se toca el radio. La caja va al USB y, si la quitas, el carro queda como estaba.'),
        ('¿Gasta muchos datos?', 'Lo que gastes viendo videos o música. Si la conectas al celular, consume de tu plan como cualquier app.')]),
    bloque_mas('Otros servicios de radio', [s for s in SERV_RAD if s[2] != u]),
])
PAGINAS[u] = documento(u, 'IA Box: configuración para CarPlay de fábrica en Bogotá | Reinicia', desc, cuerpo, migas,
                       servicio_ld(u, 'Configuración de IA Box para CarPlay y Android Auto', desc, 'Configuración de adaptadores para radios de carro'),
                       mensaje=msg, imagenes=[ia_foto], imagen_alt=ia_alt)

# ── Catálogo de estilos ────────────────────────────────────────────────
u = '/estilos-de-pantalla/'
migas = [INICIO, ('Radios de carro', '/#radios'), ('Estilos de pantalla', u)]
msg = A.RAD[2][4]
def estilo_cat(i, slug, nombre):
    src = f'estilo-{slug}.jpg'
    imagen = foto(src, f'Estilo de pantalla {nombre} para radio Android', lazy=i > 0, sizes=FOTO_GALERIA)
    boton = wa('link-o', 'Quiero este →', f'Hola Kevin, me gustó el estilo {nombre} para la pantalla del radio de mi carro.',
               alt='Pedir por correo →', icono=False)
    return f'''<figure class="est-cat">
  <a class="ampliar-estilo" href="{ruta_foto(src)}" aria-label="Ampliar {E(nombre)}">{imagen}</a>
  <figcaption><span class="mono">Estilo {i + 1:02d}</span><b class="k">{nombre}</b>{boton}</figcaption>
</figure>'''


gal = ''.join(estilo_cat(i, slug, nombre) for i, (slug, nombre) in enumerate(A.EST))
desc = 'Catálogo de estilos de pantalla para radio Android de carro: 11 diseños de inicio. Escoge uno y lo adapto a tu radio en Bogotá.'
cuerpo = f'''<section class="pag-hero pag-hero-corto">
  <div class="wrap">{migas_html(migas)}
    <span class="mono o">Catálogo</span><h1 class="k">Estilos de pantalla</h1>
    <p class="pag-lead">Escoge entre 11 diseños de ejemplo. Adapto el estilo a lo que permite tu radio.</p>
    {wa('btn principal-wa', 'Preguntar por los estilos', msg, alt='Preguntar por correo')}
  </div>
</section>
<div class="sec sec-pegada"><div class="wrap"><div class="galeria">{gal}</div></div></div>'''
PAGINAS[u] = documento(u, 'Estilos de pantalla para radio Android | Reinicia', desc, cuerpo, migas, {
    '@type': 'ItemList', '@id': BASE + u + '#estilos', 'name': 'Estilos de pantalla para radio Android',
    'itemListElement': [{'@type': 'ListItem', 'position': i, 'item': {
        '@type': 'ImageObject', 'name': n, 'contentUrl': BASE + ruta_foto(f'estilo-{f}.jpg')}}
        for i, (f, n) in enumerate(A.EST, 1)]},
    mensaje=msg, imagenes=[f'estilo-{f}.jpg' for f, _ in A.EST],
    imagen_alt='Cian futurista, diseño de ejemplo de una pantalla para radio Android')

# ── Casos ──────────────────────────────────────────────────────────────
ANCHO_RESULTADO = (480, 800, 1024)


def ruta_resultado(src, ancho=2048):
    return f'/img/webp/{Path(src).stem}-nitido-{ancho}.webp'


def foto_resultado(src, alt, clase='', *, lazy=False):
    fuentes = ', '.join(f'{ruta_resultado(src, ancho)} {ancho}w' for ancho in ANCHO_RESULTADO)
    carga = 'loading="lazy"' if lazy else 'fetchpriority="high"'
    clase_attr = f' class="{clase}"' if clase else ''
    return (f'<img{clase_attr} src="{ruta_resultado(src, 1024)}" srcset="{fuentes}"'
            f' sizes="{FOTO_CASO}" width="1024" height="600" alt="{E(alt)}" {carga} decoding="async">')


CASOS = {
    'sandero': dict(url='/casos/renault-sandero/', nombre='Renault Sandero', h1='Caso: radio Android del Renault Sandero',
        desc='Caso real: radio Android de un Renault Sandero con pantalla de inicio propia, el carro en 3D y canbus configurado. Antes y después.',
        lead='Un radio Android 7 instalado después de fábrica, con la pantalla genérica de siempre. Quedó con su propio inicio: el Sandero en 3D, hora grande y accesos a la mano.',
        hechos=[('Radio', 'Android 7, instalado después de fábrica'), ('Problema', 'Pantalla genérica y poco práctica al manejar'),
                ('Trabajo', 'Inicio propio, canbus y volante configurados'), ('Resultado', 'Su carro en 3D y todo a un toque')],
        hice=['Respaldo de la configuración antes de tocar', 'Pantalla de inicio hecha para el Sandero', 'El carro en 3D, hora y fecha grandes',
              'Canbus configurado para el volante y el tablero', 'Accesos a música, mapa y teléfono', 'Prueba con el dueño en el carro'],
        servicio=SERV_RAD[2]),
    'frontier': dict(url='/casos/nissan-frontier/', nombre='Nissan Frontier', h1='Caso: radio Android de la Nissan Frontier',
        desc='Caso real: radio Android 8.1 de una Nissan Frontier con logo de Nissan, Android Auto y CarPlay inalámbricos, mapa y música. Antes y después.',
        lead='Un radio Android 8.1 con la interfaz de fábrica. Quedó con el logo de Nissan al encender, Android Auto y CarPlay inalámbricos, y mapa y música en el inicio.',
        hechos=[('Radio', 'Android 8.1'), ('Problema', 'Interfaz de fábrica y conexión con cable'),
                ('Trabajo', 'Logo de Nissan, apps de conexión y optimización'), ('Resultado', 'Android Auto y CarPlay sin cable')],
        hice=['Respaldo de la configuración antes de tocar', 'Logo de Nissan al encender', 'Android Auto y CarPlay inalámbricos',
              'Inicio con mapa y música a un toque', 'Apps que no se usaban, fuera', 'Prueba con el dueño en el carro'],
        servicio=SERV_RAD[1]),
}
for k, n, dd, antes, despues, texto in A.CASOS:
    c = CASOS[k]
    alt_resultado = f'Pantalla del {n} después del trabajo'
    enlace_resultado = (f'href="{ruta_resultado(despues)}" data-captura="Después"'
                        f' data-captura-original="{ruta_foto(despues, detalle=True)}"')
    msg = f'Hola Kevin, vi el caso del {n} y quiero saber qué se puede hacer con el radio de mi carro.'
    migas = [INICIO, ('Casos', '/#casos'), (c['nombre'], c['url'])]
    cuerpo = f'''<section class="pag-hero pag-hero-corto">
  <div class="wrap">{migas_html(migas)}
    <span class="mono o">Caso de estudio</span><h1 class="k">{c['h1']}</h1>
    <p class="pag-lead">{c['lead']}</p>
    <p class="firma mono">{FIRMA}</p>
    {wa('btn principal-wa', 'Preguntar por mi radio', msg, alt='Preguntar por correo')}
  </div>
</section>
<div class="sec sec-pegada comp"><div class="wrap">
  <svg class="iconos" width="0" height="0" aria-hidden="true">
    <filter id="nitidez-captura" color-interpolation-filters="sRGB">
      <feConvolveMatrix order="3" kernelMatrix="0 -.125 0 -.125 1.5 -.125 0 -.125 0" edgeMode="duplicate" preserveAlpha="true"/>
    </filter>
  </svg>
  <figure class="caso-resultado">
    <figcaption><h2 class="k">Así quedó</h2></figcaption>
    <a class="resultado-imagen" {enlace_resultado} aria-label="Ampliar el después del {n}">
      {foto_resultado(despues, alt_resultado)}
      <span class="resultado-accion">Ampliar imagen</span>
    </a>
  </figure>
  <div class="tablet caso-tablet">
    <div class="ba" style="--corte:52%">
      {foto_resultado(despues, alt_resultado, 'ba-despues', lazy=True)}
      {foto(antes, f'Radio del {n} antes del trabajo', 'ba-antes', detalle=True, sizes=FOTO_CASO)}
      <span class="ba-linea" aria-hidden="true"><i>⇆</i></span>
      <span class="tag">Antes</span><span class="tag d">Después</span>
      <input class="ba-rango" type="range" min="0" max="100" value="52" aria-label="Mover para comparar antes y después">
    </div>
  </div>
  <p class="comp-texto" id="compTexto">{texto}</p>
  <div class="capturas-links">
    <a class="link" href="{ruta_foto(antes, detalle=True)}" data-captura="Antes">Ampliar el antes</a>
    <a class="link" {enlace_resultado}>Ampliar el después</a>
  </div>
  <dialog class="captura-dlg" aria-labelledby="captura-titulo">
    <div class="captura-cab">
      <h2 class="k" id="captura-titulo">Captura del radio</h2>
      <form method="dialog"><button class="btn" autofocus>Cerrar</button></form>
    </div>
    <div class="captura-vista" tabindex="0" role="region" aria-label="Captura desplazable"></div>
    <div class="captura-pie">
      <button type="button" class="btn" data-zoom>Acercar</button>
      <a class="link" data-original>Abrir imagen original</a>
    </div>
  </dialog>
  <dl class="hechos">{"".join(f'<div><dt class="mono">{a}</dt><dd class="k">{b}</dd></div>' for a, b in c['hechos'])}</dl>
</div></div>
{bloque_lista('El trabajo', 'Lo que hice.', c['hice'], oscuro=True)}
{bloque_mas('¿Quieres algo así?', [c['servicio'], ('Catálogo', 'Estilos de pantalla', '/estilos-de-pantalla/')] + [(('Casos', 'Caso ' + o['nombre'], o['url'])) for kk, o in CASOS.items() if kk != k])}'''
    PAGINAS[c['url']] = documento(c['url'], f'Caso {n}: radio Android antes y después | Reinicia', c['desc'], cuerpo, migas, {
        '@type': 'Article', '@id': BASE + c['url'] + '#caso', 'headline': c['h1'], 'description': c['desc'], 'inLanguage': 'es-CO',
        'image': [BASE + ruta_foto(f, detalle=True) for f in (despues, antes)], 'author': KEVIN, 'publisher': NEGOCIO,
        'datePublished': HOY, 'dateModified': HOY, 'mainEntityOfPage': {'@id': BASE + c['url'] + '#pagina'},
        'about': {'@id': BASE + c['servicio'][2] + '#servicio'}},
        mensaje=msg, imagenes=[despues, antes], imagen_alt=f'Radio del {n} después del trabajo', tipo='article', detalle=True)

# ── Guías como artículos ───────────────────────────────────────────────
TIPOS = [
    ('Radio nativo (no Android)', 'Casi imposible', 1,
     'El radio original del carro, con el sistema propio de la marca. Es cerrado: se ve como lo dejó el fabricante.',
     ['Fondo o colores, si el menú lo trae', 'Usar el CarPlay o Android Auto que ya traiga'],
     ['Instalar apps', 'Cambiar la pantalla de inicio', 'Cambiar el logo de arranque, casi nunca'],
     'Si trae CarPlay o Android Auto con cable, revisa si admite una <a href="/ia-box/">IA Box</a>. También puedes consultar si se puede cambiar por un radio Android.'),
    ('Radio Android', 'Según el equipo', 5,
     'Por dentro es un Android completo, como un celular sin batería. La pantalla de inicio es solo una app y se cambia por otra.',
     ['Pantalla de inicio nueva', 'Logo de la marca al encender, si el radio lo permite', 'Apps, español y letra grande'],
     ['Lo que el procesador no aguante', 'Subir la versión real de Android'],
     '<a href="/radio-android/personalizar-pantalla/">Personalizar la pantalla</a> con uno de los <a href="/estilos-de-pantalla/">11 estilos</a>.'),
    ('Android Auto y CarPlay', 'No se cambia', 1,
     'No es un radio: es tu celular proyectado en la pantalla. El diseño lo pone Google o Apple, igual en todos los carros.',
     ['Conectarlo sin cable en equipos compatibles', 'Ajustar el fondo o el orden de las apps donde el sistema lo permita'],
     ['Cambiar su diseño', 'Abrir apps que Google o Apple no permiten'],
     '<a href="/radio-android/android-auto-carplay-inalambrico/">Activarlo inalámbrico</a> y que conecte solo.'),
    ('IA Box en el puerto USB', 'Si es compatible', 4,
     'Una caja que se conecta al USB del carro y muestra sus apps Android en la pantalla de fábrica si es compatible.',
     ['Apps de video según la caja, solo con el carro parqueado', 'Apps de mapas y música según la caja', 'Quitarla y el carro queda igual'],
     ['La conexión depende de la caja y del sistema de fábrica del carro'],
     'Tú la compras y yo la <a href="/ia-box/">configuro</a>.'),
]
def tipo_html(n, v, nivel, que, si, no, oferta):
    barras = ''.join(f'<i class="{"on" if k < nivel else ""}"></i>' for k in range(5))
    return (f'<section class="tipo card"><div class="tipo-cab"><h2 class="k">{n}</h2><span class="chip{" chip-o" if nivel >= 4 else ""}">{v}</span></div>'
            f'<div class="nivel" role="img" aria-label="Personalización: {nivel} de 5">{barras}</div><p>{que}</p>'
            f'<div class="tipo-listas"><div><b class="mono">Se puede</b><ul>{"".join(f"<li>{x}</li>" for x in si)}</ul></div>'
            f'<div><b class="mono">No se puede</b><ul class="no">{"".join(f"<li>{x}</li>" for x in no)}</ul></div></div>'
            f'<p class="tipo-oferta"><b>Lo que te ofrezco:</b> {oferta}</p></section>')
GUIA_EXTRA = {0: '<div class="tipos">' + ''.join(tipo_html(*t) for t in TIPOS) + '</div>'
    + '<h2 class="k">¿Cómo sé cuál tengo?</h2><ul class="pistas">'
    + '<li><b>Busca la Play Store.</b> Si el radio puede abrir la Play Store con el celular desconectado, ejecuta Android en el propio radio.</li>'
    + '<li><b>Mira el menú.</b> Si vino con el carro y tiene el logo y los menús de la marca, casi siempre es nativo.</li>'
    + '<li><b>Desconecta el celular.</b> Si lo que usas desaparece al quitar el cable, era Android Auto o CarPlay.</li></ul>'
    + '<p>Si no estás seguro, mándame una foto de la pantalla por WhatsApp y te digo cuál es.</p>'}

GUIA_DESC = [
    'Radio nativo, radio Android, Android Auto o IA Box: cuál se puede personalizar, qué se puede cambiar en cada uno y cómo saber cuál tienes.',
    'Por qué tantos radios Android de carro dicen Android 12 si por dentro son Android 8, cómo se nota y qué significa para tu radio.',
    'Cómo activar Android Auto inalámbrico en un radio Android de carro: qué necesita tu celular, qué necesita el radio y cuándo no se puede.',
    'Las 5 causas más comunes de que un portátil se caliente y se apague, y cuáles se arreglan con un mantenimiento.',
    'Cada cuánto hacerle mantenimiento a un computador, cada cuánto cambiar la pasta térmica y las señales de que ya toca.',
]
GUIA_RESPUESTAS = [
    'Un radio Android admite cambios en su pantalla de inicio. Un radio original de fábrica suele ofrecer solo los ajustes de su menú. Android Auto y CarPlay conservan su propio diseño.',
    'La versión que aparece en Ajustes puede estar alterada. Comprueba el nivel de API del sistema. Android 8.0 usa API 26, Android 8.1 usa API 27 y Android 12 usa API 31 (32 para Android 12L).',
    'Para configurar Android Auto sin cable, revisa primero que el celular tenga Android 11 o posterior y que el radio tenga Wi-Fi de 5 GHz y una aplicación compatible. Después empareja el celular y activa la conexión inalámbrica en esa aplicación.',
    'Un portátil puede apagarse por polvo, pasta térmica reseca, un ventilador dañado, rejillas tapadas o procesos que lo mantienen bajo carga. Si se apaga repetidamente, deja que se enfríe y solicita una revisión.',
    'Una limpieza interna anual es un punto de partida. Si hay mucho polvo o mascotas, revisa el equipo a los seis meses. Adelanta la revisión si sube la temperatura o cambia el ruido del ventilador.',
]

GUIA_ALT = [
    'Pantalla de inicio personalizada con un Renault Sandero rojo',
    'Interfaz de fábrica de un radio Android de carro',
    'Pantalla del radio de la Nissan Frontier con accesos a Android Auto y CarPlay',
    'Manos revisando el disipador de un computador',
    'Interior de un portátil durante una revisión de hardware',
]

GUIA_SERVICIO = [SERV_RAD[2], SERV_RAD[0], SERV_RAD[1], SERV_PC[0], SERV_PC[1]]
GUIA_FUENTES = {
    1: '<p><a href="https://developer.android.com/guide/topics/manifest/uses-sdk-element#ApiLevels">Ver la tabla oficial de versiones y niveles de API de Android</a>.</p>',
    2: '<p><a href="https://support.google.com/androidauto/answer/6348019?hl=es-419">Consultar los requisitos de Android Auto en la ayuda de Google</a>.</p>',
}

for i, (cat, et, t, src, ps) in enumerate(A.GUIAS):
    u = A.GUIA_URL[i]
    msg = f'Hola Kevin, leí la guía «{t}» y quiero preguntar por mi caso.'
    migas = [INICIO, ('Guías', '/#guias'), (t, u)]
    rel = SERV_RAD if cat == 'radio' else SERV_PC
    otras = [('Guía', g[2], A.GUIA_URL[j]) for j, g in enumerate(A.GUIAS) if j != i and g[0] == cat]
    cuerpo = f'''<article class="articulo">
  <header class="pag-hero pag-hero-corto"><div class="wrap angosto">{migas_html(migas)}
    <span class="chip">{et}</span><h1 class="k">{t}</h1>
    <p class="firma mono">{FIRMA}</p>
    {wa('btn principal-wa', 'Pregúntame por tu caso', msg, alt='Preguntar por correo')}
  </div></header>
  <div class="wrap angosto prosa">
    <p class="respuesta">{GUIA_RESPUESTAS[i]}</p>
    {foto(src, GUIA_ALT[i], 'art-foto', sizes=FOTO_ARTICULO)}
    <h2 class="k">{('Qué puedes cambiar', 'Cómo comprobarlo', 'Pasos para conectarlo', 'Qué revisar', 'Cuándo adelantar la revisión')[i]}</h2>
    {"".join(f"<p>{x}</p>" for x in ps)}
{GUIA_FUENTES.get(i, '')}
{GUIA_EXTRA.get(i, "")}
  </div>
</article>
{bloque_mas('Sigue leyendo', otras + [GUIA_SERVICIO[i]] + [s for s in rel if s != GUIA_SERVICIO[i]][:1])}'''
    PAGINAS[u] = documento(u, t + ' | Reinicia', GUIA_DESC[i], cuerpo, migas, {
        '@type': 'Article', '@id': BASE + u + '#articulo', 'headline': t, 'description': GUIA_DESC[i],
        'image': BASE + ruta_foto(src), 'author': KEVIN, 'publisher': NEGOCIO,
        'datePublished': HOY, 'dateModified': HOY, 'mainEntityOfPage': {'@id': BASE + u + '#pagina'},
        'inLanguage': 'es-CO', 'about': {'@id': BASE + GUIA_SERVICIO[i][2] + '#servicio'},
        'abstract': GUIA_RESPUESTAS[i]},
        tipo='article', mensaje=msg, imagenes=[src], imagen_alt=GUIA_ALT[i])

# ── Escribir ───────────────────────────────────────────────────────────
for u, html_txt in PAGINAS.items():
    d = REPO + u.strip('/')
    os.makedirs(d, exist_ok=True)
    open(d + '/index.html', 'w', encoding='utf-8', newline='\n').write(html_txt)

sm = ['<?xml version="1.0" encoding="UTF-8"?>',
      '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">']
for url, (_, _, imagenes) in FICHAS.items():
    sm.append(f'  <url><loc>{BASE}{url}</loc><lastmod>{HOY}</lastmod>')
    sm.extend(f'    <image:image><image:loc>{BASE}{src}</image:loc></image:image>' for src in imagenes)
    sm.append('  </url>')
sm.append('</urlset>')
Path(REPO, 'sitemap.xml').write_text('\n'.join(sm) + '\n', encoding='utf-8', newline='\n')

llms = [
    '# Reinicia',
    '',
    '> Reinicia es el servicio de kgstudio de mantenimiento de computadores y radios Android de carro en el norte de Bogotá, Colombia. Lo presta Kevin Gonzalez, ingeniero de sistemas.',
    '',
    f'- Zona de servicio: {COBERTURA}. Con cita previa en tu conjunto o en el norte. Los radios se revisan en el parqueadero.',
    f'- Dirección comercial: {NAP}.',
    f'- Contacto: WhatsApp {TELEFONO}.',
    '- Te digo el valor antes de tocar el equipo. Garantía de 8 días sobre el trabajo.',
    '- IA Box: la compra el cliente. Reinicia verifica la compatibilidad y la configura. Usa el video solo con el carro parqueado.',
    '',
    f'- [Portada]({BASE}/) · [Preguntas frecuentes]({BASE}/#preguntas)',
]
for titulo_seccion, rutas in (
    ('Servicios', [ruta for _, _, ruta in SERV_PC + SERV_RAD]),
    ('Casos y catálogo', [*(caso['url'] for caso in CASOS.values()), '/estilos-de-pantalla/']),
    ('Guías', A.GUIA_URL),
):
    llms += ['', f'## {titulo_seccion}', '']
    for url in rutas:
        titulo, descripcion, _ = FICHAS[url]
        llms.append(f'- [{titulo.removesuffix(" | Reinicia")}]({BASE}{url}): {descripcion}')
Path(REPO, 'llms.txt').write_text('\n'.join(llms) + '\n', encoding='utf-8', newline='\n')
print(len(PAGINAS), 'páginas internas')
