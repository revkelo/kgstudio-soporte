/* ============================================================
   Reinicia - landing
   ============================================================ */

// Los datos viven en datos.js, y el número sale de ahí y de ningún otro sitio.
const D = window.REINICIA;

/* ── Botones de contacto ──────────────────────────────────────
 *
 * Cada [data-wa] lleva su propio mensaje en data-msg. Sin número válido
 * no se manda a nadie a un wa.me inexistente: el botón pasa al correo y
 * lo dice (data-alt), porque un CTA que promete WhatsApp y abre una
 * pantalla de error es peor que no tenerlo.
 */
function pintarContacto() {
  const wa = D.numeroValido();

  document.querySelectorAll('[data-wa]').forEach((el) => {
    el.href = D.enlaceContacto(el.dataset.msg);
    if (wa) {
      el.target = '_blank';
      el.rel = 'noopener';
    } else {
      el.removeAttribute('target');
      el.removeAttribute('rel');
    }

    const alterna = el.dataset.alt;
    if (!alterna) return;
    const rotulo = el.querySelector('[data-rotulo]') || el;
    if (!rotulo.dataset.original) rotulo.dataset.original = rotulo.textContent.trim();
    rotulo.textContent = wa ? rotulo.dataset.original : alterna;
  });
}

pintarContacto();

/* ── Los 11 estilos ───────────────────────────────────────────
 *
 * Se ven seis; los otros cinco están en el HTML (Google los lee) y este
 * botón los muestra. Sin JavaScript se quedan los seis, que ya bastan.
 */
(function estilos() {
  const boton = document.getElementById('verEstilos');
  const mas = document.getElementById('masEstilos');
  if (!boton || !mas) return;

  boton.addEventListener('click', () => {
    const abrir = mas.hidden;
    mas.hidden = !abrir;
    boton.setAttribute('aria-expanded', String(abrir));
    boton.textContent = abrir ? 'Ver menos ↑' : 'Ver los 11 estilos →';
  });
})();

/* ── Aparición al hacer scroll ────────────────────────────── */

const reveals = document.querySelectorAll('.reveal');

if (window.matchMedia('(prefers-reduced-motion: reduce)').matches || !('IntersectionObserver' in window)) {
  reveals.forEach((n) => n.classList.add('in'));
} else {
  const io = new IntersectionObserver((entries) => {
    entries.forEach((entry) => {
      if (!entry.isIntersecting) return;
      entry.target.classList.add('in');
      io.unobserve(entry.target);
    });
  }, { threshold: 0.14 });

  reveals.forEach((n) => io.observe(n));
}
