# Reinicia

Mantenimiento de computadores y radios Android de carro para los vecinos del conjunto.
<https://reinicia.kgstudio.top> (también responde en `pc.kgstudio.top`).

Sitio estático (HTML + CSS + JS, sin build) desplegado en Cloudflare Pages. Cada push a
`main` publica en producción.

## El número

Todo sale de `datos.js`, y de ahí lo lee la landing.

```js
whatsapp: '573053167955',   // internacional, sin + ni espacios: 57 + celular
torre: '',                  // vacío = la página no menciona torre
```

Todos los botones abren WhatsApp (`wa.me`) con un mensaje distinto según el
servicio. Si el número queda mal escrito, la página no se rompe: cada botón cae
al correo y cambia su propio texto ("Escríbeme por correo"). Un CTA que promete
WhatsApp y abre un error de WhatsApp es peor que no tenerlo.

## SEO local (Google Maps)

Esta es la página que tiene que aparecer cuando alguien busca "mantenimiento de
computadores Bogotá". El marcado del `<head>` declara el negocio con el mismo
`@id` que `kgstudio.top` y con el mismo nombre y dirección que la ficha de Google
Business: **kgstudio · Calle 155 #14-80, Bogotá D.C., Colombia** Los tres textos -ficha,
schema y pie de página- dicen exactamente lo mismo a propósito. Si cambias uno,
cambia los tres o Google deja de unir la ficha con el sitio.

Reinicia no se declara como otro negocio, sino como el `Service` que presta
kgstudio, con su catálogo de servicios (sin precios: el valor se da después de
revisar). Si agregas o quitas un servicio en `index.html`, hazlo también en el
`OfferCatalog`.

Pendientes que no se resuelven desde el código:

- El `sameAs` ya cita la ficha por su MID (`/g/11zds2s_mr`); falta `hasMap` con
  el enlace directo al mapa.
- La página sigue sin reseñas, y así debe quedarse hasta tener clientes reales
  que las autoricen (ver más abajo).

## Radios Android de carro

El segundo nicho: formateo y recuperación, optimización y personalización de
radios Android chinos. Tiene su propia tarjeta en Servicios (`#radios`), los
dos casos reales en Antes y después (`#casos`) y la galería de estilos
(`#estilos`). En el schema es un segundo `Service` (`#radios`) con su propio
`OfferCatalog`. Las preguntas van en dos columnas, computador y radio; el
texto del `FAQPage` y el de la página tienen que decir exactamente lo mismo.

Las capturas de los casos provienen de la pantalla de cada radio. Las versiones
WebP de mayor tamaño conservan los 1024 × 600 píxeles de los originales. Los 11
estilos del catálogo tienen una versión de 1400 píxeles de ancho para ampliar.

## Archivos

| Archivo | Qué hace |
| --- | --- |
| `index.html` | La landing completa |
| `styles.css` | Estilos y tokens de la marca Pista |
| `og.png` | La miniatura al compartir el enlace (1200×630) |
| `datos.js` | Número, torre y contacto. **El único archivo con datos** |
| `main.js` | Contacto, menú, carrusel del hero, pestañas, carruseles, comparador, guías y filtros |
| `img/` | Las fotos de PC y las capturas de radios, descargadas. Ver abajo |
| `robots.txt` | Rastreo abierto y ruta del sitemap |
| `sitemap.xml` | Las 16 páginas y sus imágenes principales, con el host canónico |
| `llms.txt` | Resumen de cobertura, contacto y enlaces a las páginas canónicas |

## Las fotos

En `img/`, y cada una hace un trabajo que el texto no hacía:

| Archivo | Dónde | Qué enseña |
| --- | --- | --- |
| `torre-ventilador.jpg` | Hero | La puerta "Mi computador": un técnico con el disipador de una torre |
| `portatil-abierto.jpg` | Cómo funciona | Unas manos trabajando: el paso 03, que es el que el dueño del equipo no ve |
| `svc-portatil.jpg` | Servicios | La tarjeta de portátil |
| `svc-torre.jpg` | Servicios | La tarjeta de torre |
| `svc-software.jpg` | Servicios | La tarjeta de solo software |
| `radio-fabrica.jpg` | Radios | Tarjeta de formateo: un radio chino como viene de fábrica |
| `radio-sandero-antes.jpg` / `-despues.jpg` | Hero, Radios, Antes y después | Caso Renault Sandero (placa difuminada); el "después" es también la puerta "El radio de mi carro" |
| `radio-frontier-antes.jpg` / `-despues.jpg` | Radios | Caso Nissan Frontier; el "después" va también en la tarjeta de optimización |
| `estilo-*.jpg` (11) | Estilos | Galería "Escoge cómo se ve tu radio". Son diseños de ejemplo generados con IA (Gemini), no capturas de clientes, y la página lo dice |

Las de PC son de [Unsplash](https://unsplash.com/license), cuya licencia permite uso
comercial y no exige atribución.

**Están descargadas, no enlazadas.** Una foto servida desde el dominio de un
banco de imágenes es una petición a un tercero que se entera de quién visita el
sitio, y un enlace que se rompe el día que ese banco cambie de reglas o de
formato de URL. Pesan poco y viajan con el repo.

El sitio usa WebP en varios anchos mediante `srcset` y `sizes`. Cada imagen lleva
su tamaño intrínseco y el texto alternativo que corresponde a lo que muestra.
Las imágenes fuera de la vista inicial se cargan de forma diferida. Los JPG
anteriores siguen disponibles para los enlaces ya publicados.

La ilustración de IA Box se generó con IA y está identificada en la página.
Kanit y JetBrains Mono se sirven en WOFF2 desde `fonts/`, con sus licencias OFL.


## La marca: "Pista"

Asfalto `#121214`, naranja `#FF5B1F` y hueso `#F2EEE8`, con grafito `#2A2B30` y
acero `#8A8F98` de apoyo. Títulos en **Kanit cursiva 800, en mayúsculas**; texto
en Kanit; detalles (etiquetas, cifras, chips) en JetBrains Mono. El logo es un
tacómetro con la aguja naranja arriba: el equipo vuelve a ir a toda máquina.
Bajo el nombre va "Computadores y pantallas" (no "taller").

El lema es **"Tu PC y tu radio, a toda máquina."** Se ve como titular, pero el
`<h1>` empieza con "Mantenimiento de computadores y radios Android en Bogotá",
que es lo que la gente busca; el lema va dentro del mismo `<h1>`, debajo.

Todos los colores y tipos están como variables al principio de `styles.css`.

La página va así: barra de arriba, hero en carrusel de tres slides (computadores,
radios, estilos; sin autoplay y con el `<h1>` solo en el primero), cifras, cinta
naranja, computadores en pestañas (portátil, escritorio, solo software), carrusel
de radios, comparador antes/después que se desliza (Sandero y Frontier),
carrusel de los 11 estilos, tabla contra un taller típico, cuatro pasos con la
jornada del mes, guías con enlaces a los artículos y resúmenes en la misma página, zona de servicio,
preguntas con filtro, cierre naranja y pie. WhatsApp flotante en escritorio y
barra fija abajo en celular.

**Todo el texto está en el HTML** aunque no se vea: las pestañas, los slides y
las respuestas ocultas también. Los carruseles solo deciden qué se muestra, así
que Google lee la página entera y, sin JavaScript, la página sigue sirviendo.

## Sobre testimonios

La página **no** lleva reseñas. Cuando tengas clientes reales, pídeles una frase y su
nombre con autorización, y se agrega una sección con las de verdad. Publicar
testimonios inventados en una página que cobra por un servicio es engañar a quien
llega a contratarte.


## Ver en local

```bash
python -m http.server 8000
```

## Páginas internas

Además de la portada hay 15 páginas, cada una en su carpeta (`/carpeta/index.html`), así el alojamiento las sirve con URL limpia:

| Tipo | URLs |
|---|---|
| Computadores | `/mantenimiento-portatil/`, `/mantenimiento-computador-escritorio/`, `/formatear-computador/` |
| Radios | `/radio-android/formateo/`, `/radio-android/android-auto-carplay-inalambrico/`, `/radio-android/personalizar-pantalla/` |
| IA Box | `/ia-box/` (la compra el cliente; Kevin solo la configura) |
| Catálogo | `/estilos-de-pantalla/` (solo la galería de estilos) |
| Casos | `/casos/renault-sandero/`, `/casos/nissan-frontier/` |
| Guías | `/guias/se-puede-personalizar-el-radio-del-carro/`, `/guias/radio-dice-android-12/`, `/guias/android-auto-inalambrico-radio-android/`, `/guias/portatil-se-calienta-y-se-apaga/`, `/guias/cada-cuanto-mantenimiento-computador/` |

Ninguna lleva precios: todas dicen "te digo el valor antes de tocarlo" y tienen un botón de WhatsApp.

### Cómo se generan

Las páginas no se editan a mano. Salen de `generador/`:

```
python generador/paginas.py
```

Ese comando reescribe `index.html`, las páginas internas, `sitemap.xml` y `llms.txt`.
El manifiesto `generador/imagenes.json` registra los anchos y tamaños intrínsecos de los WebP en `img/webp/`.

- `generador/sitio_comun.py`: menú, pie, botones y JSON-LD del negocio, compartidos por todas las páginas.
- `generador/inicio.py`: la portada y sus textos (servicios, casos, guías, preguntas). Las páginas internas toman de aquí sus textos, así no se desincronizan.
- `generador/paginas.py`: las páginas internas.

En Cloudflare Pages, `_routes.json` aplica `_worker.js` a `/generador` y sus subrutas,
que responden 404. `.vercelignore` excluye el generador y la configuración de
Cloudflare si se despliega en Vercel.
