from sitio_comun import *
import json

# ── HERO: tres slides, sin autoplay, todo en el HTML ───────────────────
hero = f'''<section class="hero" aria-roledescription="carrusel" aria-label="Lo que hago">
  <div class="slides">
    <div class="slide on" id="slide-0" role="tabpanel" aria-labelledby="hero-tab-0">
      <div class="wrap slide-grid">
        <div class="slide-txt">
          {migas_html([INICIO])}
          <span class="k o lema">A toda máquina.</span>
          <h1 class="k">Mantenimiento de computadores y radios Android en Bogotá</h1>
          <p class="lead">Un ingeniero de sistemas revisa tu computador o el radio de tu carro, te dice qué tiene y cuánto vale antes de tocarlo, y pagas cuando lo recibes funcionando.</p>
          <div class="ctas">{wa('btn btn-lg', 'Escríbeme por WhatsApp', alt='Escríbeme por correo')}<a class="ghost" href="#computadores">Ver servicios</a></div>
        </div>
        <div class="vis">
          <div class="vis-big">{foto('estilo-grafito.jpg', 'Pantalla de radio Android con CarPlay en el tablero de un carro', lazy=False)}<span class="vis-nota mono">Grafito · diseño de ejemplo</span></div>
          <div class="vis-card">{foto('torre-ventilador.jpg', 'Técnico cambiando el disipador y ventilador de un computador en Bogotá', lazy=False)}
            <div class="vis-card-pie"><div><span class="mono">Mantenimiento de PC</span><b class="k">Limpieza</b></div>{gauge('#121214')}</div></div>
          <span class="vis-pill"><i></i>Android Auto · CarPlay sin cable</span>
        </div>
      </div>
    </div>
    <div class="slide" id="slide-1" role="tabpanel" aria-labelledby="hero-tab-1" aria-hidden="true">
      <div class="wrap slide-grid">
        <div class="slide-txt">
          <span class="k o lema">El radio, también.</span>
          <h2 class="k">Formateo, Android Auto y CarPlay para tu radio</h2>
          <p class="lead">Esas pantallas vienen lentas, a medio traducir y llenas de apps que nadie usa. Las dejo rápidas, en español y a tu gusto, en el parqueadero y sin desmontar nada.</p>
          <div class="ctas">{wa('btn btn-lg', 'Pregúntame por tu radio', 'Hola Kevin, quiero preguntar por el radio Android de mi carro.', alt='Escríbeme por correo')}<a class="ghost" href="#radios">Ver radios</a></div>
        </div>
        <div class="vis">
          <div class="vis-big">{foto('radio-frontier-despues.jpg', 'Radio de una Nissan Frontier con mapa, música y Android Auto inalámbrico')}<span class="vis-nota mono">Nissan Frontier · caso real</span></div>
          <div class="vis-card">{foto('radio-sandero-despues.jpg', 'Radio de un Renault Sandero con pantalla de inicio personalizada')}
            <div class="vis-card-pie"><div><span class="mono">Renault Sandero</span><b class="k">Pantalla <span class="o">nueva</span></b></div>{gauge('#121214')}</div></div>
          <span class="vis-pill"><i></i>Volante y cámara intactos</span>
        </div>
      </div>
    </div>
    <div class="slide" id="slide-2" role="tabpanel" aria-labelledby="hero-tab-2" aria-hidden="true">
      <div class="wrap slide-grid">
        <div class="slide-txt">
          <span class="k o lema">A tu gusto.</span>
          <h2 class="k">Once estilos para la pantalla de tu carro</h2>
          <p class="lead">Deportivo, lujo, off-road, retro... Escoges uno y lo armo con el logo de tu carro y lo que tu radio sí puede mostrar.</p>
          <div class="ctas"><a class="btn btn-lg" href="#estilos">Ver los 11 estilos</a>{wa('ghost', 'Escribirme', 'Hola Kevin, me gustó un estilo para la pantalla del radio de mi carro.', alt='Escribir por correo', icono=False)}</div>
        </div>
        <div class="vis">
          <div class="vis-big">{foto('estilo-deportivo.jpg', 'Estilo de pantalla Deportivo rojo para radio Android')}<span class="vis-nota mono">Estilo Deportivo · diseño de ejemplo</span></div>
          <div class="vis-card">{foto('estilo-offroad.jpg', 'Estilo de pantalla Off-road 4x4 para radio Android')}
            <div class="vis-card-pie"><div><span class="mono">Estilos de pantalla</span><b class="k">11 <span class="o">para escoger</span></b></div>{gauge('#121214')}</div></div>
          <span class="vis-pill"><i></i>En español y letra grande</span>
        </div>
      </div>
    </div>
  </div>
  <div class="wrap hero-nav">
    <div class="hero-tabs" role="tablist" aria-label="Escoger slide">
      <button type="button" role="tab" class="on" aria-selected="true" id="hero-tab-0" aria-controls="slide-0" data-slide="0"><span class="mono">01</span><b class="k">Computadores</b></button>
      <button type="button" role="tab" aria-selected="false" id="hero-tab-1" aria-controls="slide-1" data-slide="1"><span class="mono">02</span><b class="k">Radios de carro</b></button>
      <button type="button" role="tab" aria-selected="false" id="hero-tab-2" aria-controls="slide-2" data-slide="2"><span class="mono">03</span><b class="k">Estilos de pantalla</b></button>
    </div>
    <div class="flechas osc"><button type="button" class="flecha" data-hero="-1" aria-label="Slide anterior">←</button><button type="button" class="flecha on" data-hero="1" aria-label="Slide siguiente">→</button></div>
  </div>
</section>'''

stats = '<section class="stats" aria-label="En cifras"><div class="wrap stats-grid">' + ''.join(
    f'<div><b class="k">{a}</b><span>{b}</span></div>' for a, b in
    [('8 días', 'de garantía en cada trabajo'), ('Sin costo', 'por preguntar y cotizar'),
     ('40–60 min', 'un mantenimiento de PC'), ('11 estilos', 'para la pantalla de tu radio')]) + '</div></section>'

mq = ' <span class="estrella">✦</span> '.join(['Mantenimiento de portátil', 'Pasta térmica', 'Formatear computador',
      'Android Auto inalámbrico', 'CarPlay', 'Formateo de radio Android', 'Pantalla personalizada', 'Respaldo de archivos'])
marquee = (f'<div class="marquee" aria-hidden="true"><div class="marquee-pista k"><span>{mq} <span class="estrella">✦</span> </span>'
           f'<span>{mq} <span class="estrella">✦</span> </span></div></div>')

# ── Pestañas de computador ─────────────────────────────────────────────
PC_URL = {'portatil': '/mantenimiento-portatil/', 'escritorio': '/mantenimiento-computador-escritorio/', 'software': '/formatear-computador/'}
PCS = [
    ('portatil', 'Portátil', 'svc-portatil.jpg', 'Mantenimiento de portátil en Bogotá: manos con destornillador sobre la placa',
     ['40 a 60 min', 'Garantía 8 días', 'En tu conjunto'], 'Mantenimiento de portátil',
     'Para el portátil que se calienta, suena o se puso lento. Lo abro, lo limpio por dentro, le cambio la pasta térmica y lo dejo optimizado.',
     ['Desarme y limpieza de ventiladores y disipador', 'Pasta térmica nueva en el procesador', 'Programas basura y arranque automático fuera',
      'Drivers y Windows al día', 'Chequeo de disco, batería y temperaturas', 'Informe de lo que encontré, sin tecnicismos'],
     'Hola Kevin, quiero un mantenimiento para mi portátil.'),
    ('escritorio', 'Computador de escritorio', 'svc-torre.jpg', 'Ventilador de una tarjeta de video dentro de una torre de escritorio',
     ['40 a 60 min', 'Garantía 8 días', 'En tu conjunto'], 'Mantenimiento de torre o escritorio',
     'Para la torre que suena como avión, se apaga sola o va lenta. Limpieza a fondo por dentro, ventiladores revisados, pasta nueva y el sistema al día.',
     ['Limpieza de ventiladores, fuente y disipador', 'Revisión de cada ventilador', 'Pasta térmica nueva en el procesador',
      'Programas basura y arranque automático fuera', 'Drivers y Windows al día', 'Chequeo de disco y temperaturas'],
     'Hola Kevin, quiero un mantenimiento para mi torre de escritorio.'),
    ('software', 'Solo software', 'svc-software.jpg', 'Teclado de computador iluminado',
     ['30 a 40 min', 'Sin abrir el equipo', 'Garantía 8 días'], 'Solo software y formateo',
     'Para el equipo que no se calienta pero va lento o está lleno de cosas. No lo abro: lo limpio por dentro del sistema y, si hace falta, lo formateo con respaldo.',
     ['Programas basura y barras fuera', 'Arranque automático optimizado', 'Temporales fuera y espacio liberado',
      'Windows y drivers al día', 'Antivirus revisado', 'Formateo con respaldo, si hace falta'],
     'Hola Kevin, quiero el servicio de solo software o formatear mi computador.'),
]
tabbar = ''.join(f'<button type="button" role="tab" id="tab-{k}" aria-controls="panel-{k}" aria-selected="{"true" if i == 0 else "false"}"{" tabindex=-1" if i else ""} class="{"on" if i == 0 else ""}">{t}</button>'
                 for i, (k, t, *_r) in enumerate(PCS))
paneles = ''.join(f'''<div class="pc-panel card" role="tabpanel" id="panel-{k}" aria-labelledby="tab-{k}"{" hidden" if i else ""}>
  {foto(src, alt)}
  <div class="pc-cuerpo">
    <div class="chips">{"".join(f'<span class="chip">{c}</span>' for c in chips)}</div>
    <h3 class="k">{h3}</h3>
    <p>{p}</p>
    <ul class="checks">{"".join(f"<li>{x}</li>" for x in lista)}</ul>
    <div class="ctas">{wa('btn', 'Pedir este servicio', msg, alt='Pedir por correo')}<a class="link" href="{PC_URL[k]}">Ver el servicio completo →</a></div>
  </div>
</div>''' for i, (k, t, src, alt, chips, h3, p, lista, msg) in enumerate(PCS))
pcsec = f'''<section class="sec" id="computadores">
  <div class="wrap">
    {head('Mantenimiento de PC en Bogotá', 'Computadores')}
    <div class="pc-tabs" role="tablist" aria-label="Tipo de equipo">{tabbar}</div>
    {paneles}
  </div>
</section>'''

# ── Carrusel de radios ─────────────────────────────────────────────────
RAD = [('Formateo de radio Android', 'Se queda en el logo o se reinicia solo: vuelve a fábrica con respaldo y sin perder el volante.', 'radio-frontier-antes.jpg', 'Respaldo antes', 'Hola Kevin, quiero formatear o recuperar el radio Android de mi carro.'),
       ('Android Auto y CarPlay inalámbrico', 'Configuro la conexión en tu radio si es compatible con tu celular.', 'radio-frontier-despues.jpg', 'Sin desmontar', 'Hola Kevin, quiero Android Auto o CarPlay inalámbrico en el radio de mi carro.'),
       ('Personalizar la pantalla', 'Inicio nuevo con el logo de tu carro, en español y con letra grande.', 'radio-sandero-despues.jpg', '11 estilos', 'Hola Kevin, quiero personalizar la pantalla del radio de mi carro.'),
       ('IA Box en el CarPlay de fábrica', 'Tu carro trae CarPlay o Android Auto: con una IA Box tienes YouTube, Netflix y apps. La compras tú, yo la dejo andando.', 'estilo-grafito.jpg', 'Solo la configuro', 'Hola Kevin, compré (o voy a comprar) una IA Box y quiero que me la configures.'),
       ('Optimización y apps', 'Fuera lo que no usas, arranque más rápido y el celular conectando solo.', 'estilo-lujo.jpg', 'Más rápido', 'Hola Kevin, quiero optimizar el radio Android de mi carro.')]
RAD_URL = ['/radio-android/formateo/', '/radio-android/android-auto-carplay-inalambrico/', '/radio-android/personalizar-pantalla/', '/ia-box/', '']
rc = ''.join(f'''<article class="rad-card">
  <div class="rad-foto">{foto(src, a + ' en Bogotá')}<span class="chip chip-o">{ch}</span></div>
  <div class="rad-cuerpo"><h3 class="k">{f'<a href="{u}">{a}</a>' if u else a}</h3><p>{b}</p>{wa('link-o', 'Pedir este servicio →', msg, alt='Pedir por correo →', icono=False)}</div>
</article>''' for (a, b, src, ch, msg), u in zip(RAD, RAD_URL))
radsec = f'''<section class="sec oscuro rail-sec" id="radios">
  <div class="wrap">{head('Radio del carro en Bogotá', 'Radios Android de carro', flechas('rail-radios', True))}
    <p class="sec-lead">Formateo, optimización y personalización de las pantallas Android que vienen en el carro o que se instalan después. En el parqueadero, sin desmontar el radio.</p></div>
  <div class="rail" role="region" id="rail-radios" tabindex="0" aria-label="Servicios de radio">{rc}</div>
  <div class="wrap rail-pie"><div class="barra"><i data-barra="rail-radios"></i></div><span class="mono" data-cuenta="rail-radios">01 / 05</span></div>
</section>'''

# ── Comparador antes / después ─────────────────────────────────────────
CASOS = [('sandero', 'Renault Sandero', 'Pantalla de inicio con su carro en 3D', 'radio-sandero-antes.jpg', 'radio-sandero-despues.jpg',
          'De la pantalla genérica de fábrica a <b>su propio carro en 3D</b>, hora grande y accesos a la mano.'),
         ('frontier', 'Nissan Frontier', 'Android Auto inalámbrico y mapa', 'radio-frontier-antes.jpg', 'radio-frontier-despues.jpg',
          'De la interfaz de fábrica a <b>mapa, música y Android Auto inalámbrico</b> a un toque.')]
s0 = CASOS[0]
selh = ''.join(f'''<button type="button" class="caso-sel{" on" if i == 0 else ""}" aria-pressed="{"true" if i == 0 else "false"}"
  data-caso="{k}" data-antes="/img/{a}" data-despues="/img/{d}" data-nombre="{n}" data-texto="{E(t)}">
  {foto(d, '')}<b class="k">{n}</b><span>{dd}</span></button>''' for i, (k, n, dd, a, d, t) in enumerate(CASOS))
comp = f'''<section class="sec comp" id="casos">
  <div class="wrap">
    {head('Casos de estudio', 'Desliza y compara.')}
    <div class="comp-grid">
      <div>
        <div class="tablet">
          <div class="ba" style="--corte:52%">
            <img class="ba-despues" src="/img/{s0[4]}" alt="Radio del {s0[1]} después del trabajo" width="800" height="469" loading="lazy" decoding="async">
            <img class="ba-antes" src="/img/{s0[3]}" alt="Radio del {s0[1]} antes: pantalla de fábrica" width="800" height="469" loading="lazy" decoding="async">
            <span class="ba-linea" aria-hidden="true"><i>⇆</i></span>
            <span class="tag">Antes</span><span class="tag d">Después</span>
            <input class="ba-rango" type="range" min="0" max="100" value="52" aria-label="Mover para comparar antes y después">
          </div>
        </div>
        <p class="comp-texto" id="compTexto">{s0[5]}</p>
      </div>
      <div class="comp-lado">
        {selh}
        <div class="cifras">
          <span class="mono">También reviso tu portátil</span>
          <p>Mido la temperatura y el tiempo de arranque y te muestro los resultados al entregar.</p>
        </div>
        <p class="casos-links">Caso completo: <a class="link" href="/casos/renault-sandero/">Renault Sandero →</a> <a class="link" href="/casos/nissan-frontier/">Nissan Frontier →</a></p>
      </div>
    </div>
  </div>
</section>'''

# ── Carrusel de estilos ────────────────────────────────────────────────
EST = [('cian', 'Cian futurista'), ('grafito', 'Grafito con CarPlay'), ('deportivo', 'Deportivo rojo'), ('claro', 'Claro minimal'),
       ('offroad', 'Off-road 4x4'), ('neon', 'Neón eléctrico'), ('lujo', 'Lujo café'), ('lima', 'Verde lima'),
       ('ceramica', 'Cerámica cálida'), ('retro', 'Retro synthwave'), ('tactico', 'Táctico verde')]
ec = ''.join(f'<figure class="est">{foto("estilo-" + f + ".jpg", "Estilo de pantalla " + n + " para radio Android")}'
             f'<figcaption><b class="k">{n}</b><span class="mono">Estilo {i + 1:02d}</span></figcaption></figure>' for i, (f, n) in enumerate(EST))
estsec = f'''<section class="sec arena rail-sec" id="estilos">
  <div class="wrap">{head('Personalización', 'Escoge cómo se ve tu radio.', flechas('rail-estilos'))}</div>
  <div class="rail" role="region" id="rail-estilos" tabindex="0" aria-label="Estilos de pantalla">{ec}</div>
  <div class="wrap rail-pie"><div class="puntos" data-puntos="rail-estilos"></div>
    <span class="mut">Diseños de ejemplo: el tuyo se arma con lo que tu radio sí puede mostrar. <a class="link" href="/estilos-de-pantalla/">Ver el catálogo →</a> {wa('link', '¿Te gustó uno? Escríbeme →', 'Hola Kevin, me gustó un estilo para la pantalla del radio de mi carro.', alt='¿Te gustó uno? Escríbeme por correo →', icono=False)}</span></div>
</section>'''

# ── Tabla ──────────────────────────────────────────────────────────────
ROWS = [('Te dice el precio antes de tocar', '✓', 'A veces'), ('Respaldo de archivos y de la config del carro', '✓', 'No siempre'),
        ('Lo hace un ingeniero de sistemas', '✓', '—'), ('Garantía', '8 días', 'Varía'),
        ('El equipo no sale de tu conjunto', '✓', 'Hay que llevarlo'), ('Radio sin desmontar', '✓', 'Suele desmontarse'),
        ('Te explica qué hizo', '✓', '—')]
tabla = f'''<section class="sec" id="por-que">
  <div class="wrap">
    {head('Por qué Reinicia', 'No es un local de esquina.')}
    <div class="card tabla-caja">
      <table class="tabla">
        <caption class="sr">Reinicia comparado con un taller típico</caption>
        <thead><tr><th scope="col" class="mono">Lo que importa</th><th scope="col" class="t-rei">{gauge('#121214', '#F2EEE8')}<b class="k">Reinicia</b></th><th scope="col" class="mono">Taller típico</th></tr></thead>
        <tbody>{"".join(f'<tr><th scope="row">{a}</th><td class="t-rei k o">{b}</td><td>{c}</td></tr>' for a, b, c in ROWS)}</tbody>
      </table>
    </div>
  </div>
</section>'''

# ── Pasos ──────────────────────────────────────────────────────────────
ST = [('Me escribes', 'Por WhatsApp: qué equipo o qué carro, y la hora.'), ('Te digo qué tiene', 'Y cuánto vale, antes de tocar nada.'),
      ('Lo arreglo', 'Con respaldo primero, en tu conjunto o el parqueadero.'), ('Te lo entrego', 'Funcionando y explicado. Pagas al recibir.')]
pasos = f'''<section class="sec oscuro" id="proceso">
  <div class="wrap">
    {head('Cómo trabajo', 'Cuatro pasos. Sin letra pequeña.')}
    <ol class="pasos">{"".join(f'<li class="{"on" if i < 2 else ""}"><span class="k num">{i + 1}</span><h3 class="k">{a}</h3><p>{b}</p></li>' for i, (a, b) in enumerate(ST))}</ol>
    <div class="pasos-bajo" id="jornada">
      <figure class="foto-trabajo">{foto('portatil-abierto.jpg', 'Técnico haciendo mantenimiento a un portátil abierto')}<figcaption><b class="k">Con respaldo primero</b><span>Así se ve un portátil por dentro durante el mantenimiento.</span></figcaption></figure>
      <div class="jornada">
        <div><span class="mono o">Jornada del mes</span><h3 class="k">Un sábado al mes, en tu conjunto.</h3><p>Computadores arriba, radios en el parqueadero. Tarifa de jornada y cupos por turno.</p></div>
        {wa('btn', 'Apartar mi turno', 'Hola Kevin, quiero apartar un turno para la jornada del mes.', alt='Apartar por correo', icono=False)}
      </div>
    </div>
  </div>
</section>'''

# ── Guías: cada tarjeta abre la guía completa aquí mismo ──────────────
GUIAS = [
    ('radio', 'Radio', '¿Se puede personalizar el radio de mi carro?', 'radio-sandero-despues.jpg',
     ['Depende del sistema que tenga por dentro, no de la marca del carro. Hay cuatro casos y en cada uno se puede hacer algo distinto.',
      'El radio nativo, el original de fábrica con el sistema de la marca, es cerrado: personalizarlo es casi imposible. En un radio Android puedes cambiar el inicio según lo que permita el equipo. Android Auto y CarPlay conservan su diseño. Una IA Box puede dar acceso a apps en un radio nativo si la caja es compatible. Usa los videos solo con el carro parqueado.']),
    ('radio', 'Radio', '¿Por qué mi radio dice Android 12 si es Android 8?', 'radio-frontier-antes.jpg',
     ['Muchos radios Android de carro muestran en Ajustes una versión más nueva que la que tienen de verdad. El fabricante cambia el texto que se ve, no el sistema que corre por debajo.',
      'Se nota en dos cosas: el procesador y la memoria son de gama baja (muchos traen 1 o 2 GB de RAM), y hay apps que no instalan porque piden una versión que el radio dice tener pero no tiene.',
      'No quiere decir que esté dañado. Lo que importa es qué admite tu equipo. Android Auto, CarPlay, mapas y música dependen del radio y de las apps disponibles. Te reviso cuál es la versión real y qué esperar de tu radio.']),
    ('radio', 'Radio', 'Cómo activar Android Auto inalámbrico en un radio Android', 'radio-frontier-despues.jpg',
     ['Muchos radios ya traen la app que conecta el celular (ZLINK, CarbitLink u otra), pero el modo inalámbrico viene apagado o mal configurado.',
      'Lo general: empareja primero el celular por Bluetooth, entra a la app de conexión del radio, activa el modo inalámbrico y deja que el celular se conecte al Wi-Fi que crea el radio. Para Android Auto sin cable el celular necesita Android 11 o más nuevo.',
      'Si tu radio no tiene Wi-Fi de 5 GHz o la app no trae la opción, no se puede sin cambiar algo de hardware. Eso te lo digo antes de cobrarte.']),
    ('pc', 'Computador', 'Mi portátil se calienta y se apaga: 5 causas', 'torre-ventilador.jpg',
     ['1. Polvo en el ventilador y en las aletas del disipador: el aire caliente no sale.',
      '2. Pasta térmica reseca. Con el tiempo puede perder eficacia y el procesador se puede calentar más.',
      '3. Un ventilador gastado que gira lento o hace ruido.',
      '4. Usarlo sobre la cama o una cobija, que tapa las rejillas de abajo.',
      '5. Programas pesados o basura corriendo en segundo plano. Una limpieza ayuda si hay polvo. Si el ventilador está dañado, puede tocar cambiarlo. Usa el equipo sobre una superficie firme y revisa qué programas están abiertos.']),
    ('pc', 'Computador', '¿Cada cuánto hacerle mantenimiento al computador?', 'portatil-abierto.jpg',
     ['Como regla, una limpieza interna al año. Cada seis meses si hay mascotas, mucho polvo o si lo usas para juegos o edición.',
      'Revisa el estado de la pasta térmica si las temperaturas suben. El tiempo para cambiarla depende del equipo y de su uso.',
      'Las señales de que ya toca: el ventilador suena más que antes, el equipo quema por debajo o se demora más en arrancar.']),
]
GUIA_URL = ['/guias/se-puede-personalizar-el-radio-del-carro/', '/guias/radio-dice-android-12/', '/guias/android-auto-inalambrico-radio-android/', '/guias/portatil-se-calienta-y-se-apaga/', '/guias/cada-cuanto-mantenimiento-computador/']
gc = ''.join(f'''<article class="guia" data-cat="{cat}">
  {foto(src, '')}<div class="chips"><span class="chip">{et}</span><span class="mono mut">Guía corta</span></div><h3 class="k"><a class="guia-btn" href="{GUIA_URL[i]}">{t}</a></h3>
  <button type="button" class="link guia-resumen" data-guia="guia-{i}">Ver resumen</button>
</article>''' for i, (cat, et, t, src, _p) in enumerate(GUIAS))
dialogs = ''.join(f'''<dialog class="guia-dlg" id="guia-{i}" aria-labelledby="guia-{i}-t">
  <form method="dialog"><button class="cerrar" aria-label="Cerrar">×</button></form>
  <span class="chip">{et}</span><h2 class="k" id="guia-{i}-t">{t}</h2>{"".join(f"<p>{x}</p>" for x in ps)}
  <p class="guia-firma">Kevin Gonzalez, ingeniero de sistemas · <a class="link" href="{GUIA_URL[i]}">Abrir como artículo →</a></p>
  {wa('btn', 'Pregúntame por tu caso', 'Hola Kevin, leí la guía "' + t + '" y quiero preguntar por mi caso.', alt='Preguntar por correo')}
</dialog>''' for i, (cat, et, t, src, ps) in enumerate(GUIAS))
pill = lambda t, f, on=False: f'<button type="button" class="pill{" on" if on else ""}" data-filtro="{f}" aria-pressed="{"true" if on else "false"}">{t}</button>'
guias = f'''<section class="sec rail-sec" id="guias">
  <div class="wrap">{head('Guías Reinicia', 'Aprende antes de pagar.', flechas('rail-guias'))}
    <div class="pills" data-filtra="rail-guias">{pill('Todas', 'todas', True)}{pill('Computador', 'pc')}{pill('Radio del carro', 'radio')}</div></div>
  <div class="rail" role="region" id="rail-guias" tabindex="0" aria-label="Guías">{gc}</div>
</section>{dialogs}'''

# ── Zona ───────────────────────────────────────────────────────────────
mapa = '''<svg viewBox="0 0 560 380" role="img" aria-label="Mapa de la zona: Calle 155 con Carrera 14, norte de Bogotá"><rect width="560" height="380" fill="#1C1C20"/><g stroke="#2E2F35" stroke-width="10" fill="none"><path d="M0 90 H560"/><path d="M0 220 H560"/><path d="M0 320 H560"/><path d="M120 0 V380"/><path d="M300 0 V380"/><path d="M440 0 V380"/></g><g stroke="#3A3B42" stroke-width="22" fill="none"><path d="M210 0 V380"/><path d="M0 160 H560"/></g><text x="222" y="30" font-family="JetBrains Mono, monospace" font-size="12" fill="#8A8F98">CRA 14</text><text x="12" y="150" font-family="JetBrains Mono, monospace" font-size="12" fill="#8A8F98">CALLE 155</text><circle cx="210" cy="160" r="70" fill="#FF5B1F" opacity=".12"/><circle cx="210" cy="160" r="16" fill="#FF5B1F"/><circle cx="210" cy="160" r="6" fill="#121214"/></svg>'''
zona = f'''<section class="sec oscuro" id="zona">
  <div class="wrap zona">
    <div>
      <span class="mono o">Zona de servicio</span>
      <h2 class="k">Norte de Bogotá.<br>Voy a tu conjunto.</h2>
      <p class="sec-lead">Computadores en tu apartamento o en el mío; radios en el parqueadero, sin desmontar nada.</p>
      <div class="nap"><b class="k">kgstudio · Reinicia</b><span class="foot-nap">kgstudio · Calle 155 #14-80, Bogotá D.C., Colombia</span>{wa('wa-txt', 'WhatsApp +57 305 316 7955', alt='Escribir por correo', icono=False)}
        <a class="link-o" href="https://www.google.com/search?kgmid=/g/11zds2s_mr" target="_blank" rel="noopener">Ver en Google Maps ↗</a></div>
    </div>
    <div class="mapa">{mapa}</div>
  </div>
</section>'''

# ── Preguntas ──────────────────────────────────────────────────────────
FAQ = [
    ('pc', '¿Cuánto cuesta el mantenimiento de un computador en Bogotá?', 'Depende del equipo y de la falla, así que no pongo una lista que después no se cumpla. Lo reviso y te digo el valor exacto antes de tocar nada; preguntar no cuesta.'),
    ('radio', '¿Se puede activar Android Auto inalámbrico en un radio chino?', 'Depende del radio y del celular. Para Android Auto sin cable necesitas Android 11 o más nuevo en el celular y Wi-Fi de 5 GHz en el radio. Reviso si funciona sin cable o si se puede configurar con cable.'),
    ('pc', '¿Pierdo mis archivos si formatean el computador?', 'No. Antes de formatear o cambiar un disco hago una copia de tus documentos, fotos y descargas, y te la entrego junto con el equipo.'),
    ('radio', '¿Si formatean el radio pierdo el volante o la cámara?', 'No. Antes de tocar nada saco respaldo de la configuración del carro (canbus, botones del volante y cámara de reversa) y te lo dejo funcionando igual que antes.'),
    ('pc', '¿Cuánto se demora el mantenimiento?', 'El mantenimiento toma entre 40 y 60 minutos. Si hay que cambiar una pieza depende del repuesto, y te aviso el tiempo estimado cuando te paso el precio.'),
    ('radio', 'Mi radio dice Android 12, ¿es verdad?', 'Muchas veces no. Varios radios muestran una versión de Android más nueva que la que tienen de verdad. Te digo cuál es la real y qué puede correr, para que sepas qué esperar de él.'),
    ('radio', '¿Por qué un radio Android se puede personalizar?', 'Porque por dentro es un Android completo: la pantalla de inicio es una app que se cambia por otra hecha para tu carro, y el logo de arranque es una imagen. Android Auto y CarPlay no se personalizan porque vienen de tu celular, pero quedan a un toque desde el inicio nuevo.'),
    ('radio', 'Mi radio es el original del carro, no Android. ¿Se puede personalizar?', 'Casi nunca. Los radios nativos de fábrica tienen un sistema cerrado de la marca: no dejan instalar apps ni cambiar la pantalla de inicio, solo lo que su propio menú permita. Una IA Box compatible puede mostrar apps en esa pantalla si tu carro trae CarPlay o Android Auto con cable de fábrica. Los videos son solo con el carro parqueado.'),
    ('radio', '¿Hay que desmontar el radio?', 'No. Todo se hace desde la misma pantalla, en el parqueadero, sin quitar el radio del tablero ni tocar cables.'),
    ('pc', '¿Atienden Mac?', 'Sí para software, respaldos y configuración. Para cambio de piezas trabajo sobre todo equipos Windows: si es un Mac, escríbeme y te digo de una si puedo o no.'),
    ('pc', '¿Dan garantía?', 'Sí, 8 días sobre el trabajo. Si algo falla por lo que hice, lo reviso sin costo. Los repuestos van con la garantía del fabricante.'),
]
faq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "@id": "https://reinicia.kgstudio.top/#faq",
          "url": "https://reinicia.kgstudio.top/", "inLanguage": "es-CO",
          "about": [{"@id": "https://reinicia.kgstudio.top/#servicio"}, {"@id": "https://reinicia.kgstudio.top/#radios"}],
          "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for _c, q, a in FAQ]}
fq = ''.join(f'<details class="qa" data-cat="{c}"{" open" if i < 2 else ""}><summary><h3 class="k">{q}</h3><span class="qa-signo" aria-hidden="true"></span></summary><p>{a}</p></details>'
             for i, (c, q, a) in enumerate(FAQ))
faq = f'''<section class="sec" id="preguntas">
  <div class="wrap faq">
    <div><span class="mono o">Preguntas frecuentes</span><h2 class="k">Respuestas claras.</h2>
      <div class="pills" data-filtra="faq-lista">{pill('Todas', 'todas', True)}{pill('Computador', 'pc')}{pill('Radio', 'radio')}</div></div>
    <div id="faq-lista">{fq}</div>
  </div>
</section>'''

cta = f'''<div class="cta" id="contacto">
  <div class="wrap cta-in">
    <div><p class="k">Tu PC y tu radio,<br>a toda máquina.</p><p>Escríbeme. Te digo el valor antes de tocarlo.</p></div>
    {wa('btn btn-osc btn-lg', 'WhatsApp +57 305 316 7955', alt='Escribir por correo')}
  </div>
</div>'''

TITLE = 'Mantenimiento de PC y radios Android en Bogotá | Reinicia'
DESC = 'Mantenimiento de computadores y radios Android de carro en Bogotá: formateo, Android Auto y CarPlay. Ingeniero de sistemas, precio antes de tocarlo.'
assert len(DESC) <= 160

page = f'''<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">
<title>{TITLE}</title>
<meta name="description" content="{DESC}">
<link rel="canonical" href="https://reinicia.kgstudio.top/">
<meta name="author" content="Kevin Gonzalez">
<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">
<meta name="geo.region" content="CO-DC">
<meta name="geo.placename" content="Bogotá">
<meta property="og:type" content="website">
<meta property="og:url" content="https://reinicia.kgstudio.top/">
<meta property="og:site_name" content="Reinicia · kgstudio">
<meta property="og:title" content="Reinicia · Tu PC y tu radio, a toda máquina">
<meta property="og:description" content="Mantenimiento de computadores y radios Android de carro en Bogotá. Lo hace un ingeniero de sistemas y te dice el precio antes de tocarlo.">
<meta property="og:image" content="https://reinicia.kgstudio.top/og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Reinicia: mantenimiento de computadores y radios Android en Bogotá">
<meta property="og:locale" content="es_CO">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="https://reinicia.kgstudio.top/og.png">
<meta name="theme-color" content="#121214">
<link rel="icon" href="{FAVICON}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Kanit:ital,wght@0,400;0,500;0,600;0,700;1,700;1,800&family=JetBrains+Mono:wght@500;700&display=swap" rel="stylesheet">
<link rel="preload" as="image" href="/img/estilo-grafito.jpg">
<link rel="stylesheet" href="/styles.css">

{bloque}
{ld(migas_ld([INICIO]))}

<!-- Estas preguntas son las mismas de la sección Preguntas, palabra por
     palabra. Si cambias una respuesta en la página, cámbiala aquí igual:
     Google compara los dos textos. -->
<script type="application/ld+json">
{json.dumps(faq_ld, ensure_ascii=False, indent=2)}
</script>
</head>
<body>

<a class="skip" href="#computadores">Ir a los servicios</a>
{topbar}
{nav}

<main id="top">
{hero}
{stats}
{marquee}
{pcsec}
{radsec}
{comp}
{estsec}
{tabla}
{pasos}
{guias}
{zona}
{faq}
{cta}
</main>

{pie}
{flota}

<script src="/datos.js" defer></script>
<script src="/main.js" defer></script>
</body>
</html>
'''
open(REPO + 'index.html', 'w', encoding='utf-8', newline='\n').write(page)
print('ok', len(page))
