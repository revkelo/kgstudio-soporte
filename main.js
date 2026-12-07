/* ============================================================
   Reinicia - landing, versión marca grande
   ------------------------------------------------------------
   Todo el contenido está escrito en el HTML: los carruseles,
   las pestañas y los filtros solo deciden qué se ve. Así Google
   lo lee completo y, sin JavaScript, la página sigue sirviendo.
   ============================================================ */

const D = window.REINICIA;
const $ = (s, r = document) => r.querySelector(s);
const $$ = (s, r = document) => [...r.querySelectorAll(s)];
const quieto = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

/* ── Botones de contacto ──────────────────────────────────────
 * Cada [data-wa] lleva su mensaje en data-msg. Sin número válido el
 * botón cae al correo y lo dice (data-alt): un CTA que promete
 * WhatsApp y abre un error es peor que no tenerlo.
 */
(function contacto() {
  const wa = D.numeroValido();
  $$('[data-wa]').forEach((el) => {
    el.href = D.enlaceContacto(el.dataset.msg);
    if (wa) { el.target = '_blank'; el.rel = 'noopener'; }
    const alterna = el.dataset.alt;
    if (!alterna || wa) return;
    const rotulo = el.querySelector('[data-rotulo]') || el;
    rotulo.textContent = alterna;
  });
})();

/* ── Menú del celular ─────────────────────────────────────── */
(function menu() {
  const nav = $('.nav');
  const boton = $('.hamb');
  if (!nav || !boton) return;
  const poner = (abierto) => {
    nav.classList.toggle('abierto', abierto);
    boton.setAttribute('aria-expanded', String(abierto));
    boton.setAttribute('aria-label', abierto ? 'Cerrar menú' : 'Abrir menú');
  };
  boton.addEventListener('click', () => poner(!nav.classList.contains('abierto')));
  $$('.nav-links a').forEach((a) => a.addEventListener('click', () => poner(false)));
  document.addEventListener('keydown', (e) => { if (e.key === 'Escape') poner(false); });
})();

/* ── Hero: tres slides, sin autoplay ──────────────────────────
 * Arranca quieto para no mover la página mientras carga; cambia con
 * las pestañas, las flechas o deslizando el dedo.
 */
(function hero() {
  const slides = $$('.slide');
  const tabs = $$('.hero-tabs [data-slide]');
  if (!slides.length) return;
  let actual = 0;

  function ir(n) {
    actual = (n + slides.length) % slides.length;
    slides.forEach((s, i) => {
      const on = i === actual;
      s.classList.toggle('on', on);
      s.setAttribute('aria-hidden', String(!on));
      // Lo que no se ve no se puede enfocar con el teclado
      $$('a, button', s).forEach((el) => { el.tabIndex = on ? 0 : -1; });
    });
    tabs.forEach((t, i) => {
      t.classList.toggle('on', i === actual);
      t.setAttribute('aria-selected', String(i === actual));
    });
  }

  tabs.forEach((t) => t.addEventListener('click', () => ir(Number(t.dataset.slide))));
  $$('[data-hero]').forEach((b) => b.addEventListener('click', () => ir(actual + Number(b.dataset.hero))));

  let x0 = null;
  const zona = $('.slides');
  zona.addEventListener('touchstart', (e) => { x0 = e.touches[0].clientX; }, { passive: true });
  zona.addEventListener('touchend', (e) => {
    if (x0 === null) return;
    const dx = e.changedTouches[0].clientX - x0;
    if (Math.abs(dx) > 50) ir(actual + (dx < 0 ? 1 : -1));
    x0 = null;
  });

  ir(0);
})();

/* ── Pestañas de computador ───────────────────────────────── */
(function pestanas() {
  const tabs = $$('.pc-tabs [role="tab"]');
  if (!tabs.length) return;
  function activar(tab, enfocar) {
    tabs.forEach((t) => {
      const on = t === tab;
      t.classList.toggle('on', on);
      t.setAttribute('aria-selected', String(on));
      t.tabIndex = on ? 0 : -1;
      document.getElementById(t.getAttribute('aria-controls')).hidden = !on;
    });
    if (enfocar) tab.focus();
  }
  tabs.forEach((t, i) => {
    t.addEventListener('click', () => activar(t));
    t.addEventListener('keydown', (e) => {
      const paso = { ArrowRight: 1, ArrowLeft: -1 }[e.key];
      if (!paso) return;
      e.preventDefault();
      activar(tabs[(i + paso + tabs.length) % tabs.length], true);
    });
  });
})();

/* ── Carriles: radios, estilos y guías ────────────────────────
 * Son listas con scroll horizontal de verdad (se arrastran con el
 * dedo o con el trackpad); las flechas solo empujan una tarjeta.
 */
$$('.rail').forEach((rail) => {
  const id = rail.id;
  const prev = $(`[data-prev="${id}"]`);
  const next = $(`[data-next="${id}"]`);
  const barra = $(`[data-barra="${id}"]`);
  const cuenta = $(`[data-cuenta="${id}"]`);
  const puntos = $(`[data-puntos="${id}"]`);
  const visibles = () => [...rail.children].filter((c) => !c.hidden);

  const paso = () => {
    const [a, b] = visibles();
    return a && b ? b.offsetLeft - a.offsetLeft : rail.clientWidth * 0.8;
  };
  const indice = () => {
    const p = paso();
    return p ? Math.round(rail.scrollLeft / p) : 0;
  };

  if (prev) prev.addEventListener('click', () => rail.scrollBy({ left: -paso(), behavior: quieto ? 'auto' : 'smooth' }));
  if (next) next.addEventListener('click', () => rail.scrollBy({ left: paso(), behavior: quieto ? 'auto' : 'smooth' }));

  let bolitas = [];
  function armarPuntos() {
    if (!puntos) return;
    puntos.innerHTML = '';
    bolitas = visibles().map((_, i) => {
      const b = document.createElement('button');
      b.type = 'button';
      b.setAttribute('aria-label', `Ir al ${i + 1}`);
      b.addEventListener('click', () => rail.scrollTo({ left: i * paso(), behavior: quieto ? 'auto' : 'smooth' }));
      puntos.appendChild(b);
      return b;
    });
  }

  function pintar() {
    const total = visibles().length;
    const max = rail.scrollWidth - rail.clientWidth;
    const i = Math.min(indice(), total - 1);
    if (barra) barra.style.width = `${Math.max(100 / total, max > 0 ? (rail.scrollLeft / max) * 100 : 100)}%`;
    if (cuenta) cuenta.textContent = `${String(i + 1).padStart(2, '0')} / ${String(total).padStart(2, '0')}`;
    bolitas.forEach((b, j) => b.classList.toggle('on', j === i));
    if (prev) { prev.disabled = rail.scrollLeft < 4; prev.classList.toggle('on', false); }
    if (next) { next.disabled = rail.scrollLeft > max - 4; next.classList.toggle('on', !next.disabled); }
  }

  rail.addEventListener('scroll', () => requestAnimationFrame(pintar), { passive: true });
  addEventListener('resize', pintar);
  rail.addEventListener('rail:cambio', () => { armarPuntos(); rail.scrollLeft = 0; pintar(); });
  armarPuntos();
  pintar();
});

/* ── Filtros (guías y preguntas) ──────────────────────────── */
$$('.pills[data-filtra]').forEach((grupo) => {
  const destino = document.getElementById(grupo.dataset.filtra);
  const botones = $$('.pill', grupo);
  botones.forEach((b) => b.addEventListener('click', () => {
    const f = b.dataset.filtro;
    botones.forEach((x) => {
      x.classList.toggle('on', x === b);
      x.setAttribute('aria-pressed', String(x === b));
    });
    $$('[data-cat]', destino).forEach((item) => { item.hidden = f !== 'todas' && item.dataset.cat !== f; });
    destino.dispatchEvent(new Event('rail:cambio'));
  }));
});

/* ── Comparador antes / después ───────────────────────────── */
(function comparador() {
  const ba = $('.ba');
  if (!ba) return;
  const rango = $('.ba-rango', ba);
  const antes = $('.ba-antes', ba);
  const despues = $('.ba-despues', ba);
  const texto = document.getElementById('compTexto');

  rango.addEventListener('input', () => ba.style.setProperty('--corte', `${rango.value}%`));

  $$('.caso-sel').forEach((b) => b.addEventListener('click', () => {
    $$('.caso-sel').forEach((x) => {
      x.classList.toggle('on', x === b);
      x.setAttribute('aria-pressed', String(x === b));
    });
    const n = b.dataset.nombre;
    antes.srcset = b.dataset.antesSrcset;
    antes.src = b.dataset.antes;
    antes.alt = `Radio del ${n} antes: pantalla de fábrica`;
    despues.srcset = b.dataset.despuesSrcset;
    despues.src = b.dataset.despues;
    despues.alt = `Radio del ${n} después del trabajo`;
    texto.innerHTML = b.dataset.texto;
    rango.value = 52;
    ba.style.setProperty('--corte', '52%');
  }));
})();

/* ── Ampliación de capturas de casos ────────────────────────── */
(function ampliarCaptura() {
  const dialogo = $('.captura-dlg');
  if (!dialogo || typeof dialogo.showModal !== 'function') return;

  const vista = $('.captura-vista', dialogo);
  const titulo = $('#captura-titulo', dialogo);
  const zoom = $('[data-zoom]', dialogo);
  const original = $('[data-original]', dialogo);
  const imagen = new Image();
  imagen.width = 1024;
  imagen.height = 600;
  vista.append(imagen);

  function ajustarZoom(ampliado) {
    vista.classList.toggle('zoom', ampliado);
    zoom.textContent = ampliado ? 'Ajustar a la pantalla' : 'Acercar';
    const x = ampliado ? (vista.scrollWidth - vista.clientWidth) / 2 : 0;
    const y = ampliado ? (vista.scrollHeight - vista.clientHeight) / 2 : 0;
    vista.scrollTo(x, y);
  }

  $$('[data-captura]').forEach((enlace) => enlace.addEventListener('click', (e) => {
    if (e.ctrlKey || e.metaKey || e.shiftKey || e.altKey) return;
    e.preventDefault();
    const ampliacion = enlace.dataset.capturaOriginal;
    titulo.textContent = enlace.dataset.captura;
    imagen.alt = 'Captura del radio · ' + enlace.dataset.captura;
    vista.classList.toggle('resultado', Boolean(ampliacion));
    imagen.src = enlace.href;
    original.href = ampliacion || enlace.href;
    ajustarZoom(false);
    dialogo.showModal();
  }));

  zoom.addEventListener('click', () => ajustarZoom(!vista.classList.contains('zoom')));
})();

/* ── Guías: se abren aquí mismo ───────────────────────────── */
$$('[data-guia]').forEach((b) => {
  const dlg = document.getElementById(b.dataset.guia);
  if (!dlg || typeof dlg.showModal !== 'function') return;
  b.addEventListener('click', () => dlg.showModal());
  dlg.addEventListener('click', (e) => { if (e.target === dlg) dlg.close(); });
});

/* ── Aparición al hacer scroll ────────────────────────────── */
(function aparicion() {
  const items = $$('.sec-head, .pc-panel, .tablet, .tabla-caja, .pasos, .zona, .faq');
  if (quieto || !('IntersectionObserver' in window)) return;
  items.forEach((n) => n.classList.add('reveal'));
  const io = new IntersectionObserver((entries) => {
    entries.forEach((e) => {
      if (!e.isIntersecting) return;
      e.target.classList.add('in');
      io.unobserve(e.target);
    });
  }, { threshold: 0.12 });
  items.forEach((n) => io.observe(n));
})();
