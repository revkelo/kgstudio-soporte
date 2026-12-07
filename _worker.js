export default {
  fetch(request, env) {
    const { pathname } = new URL(request.url);
    if (pathname === '/generador' || pathname.startsWith('/generador/')) {
      return new Response('Página no encontrada.', { status: 404 });
    }
    return env.ASSETS.fetch(request);
  },
};
