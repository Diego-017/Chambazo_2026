/* Tutoriales guiados: resaltan una parte de la pantalla y explican qué es y cómo usarla.
   Sin librerías externas. Uso:
     ChzTour.start(pasos, {clave:'kyc', tipo:'pagina'})
     ChzTour.menu()   -> abre el listado de tutoriales (lee el JSON #tour-data)
   Paso: {sel, t, x, lista:[...], tip:'...', icono:'bi-...', menu:true, accion:{texto, menu:true}}
   `sel` puede ser texto o lista de textos (se usa el primero que exista). Sin `sel` = tarjeta al centro. */
(function () {
  'use strict';
  var DATA = null, root, hole, tip, S = null, previo = null;
  var esMovil = function () { return window.innerWidth < 700; };

  function leerDatos() {
    if (DATA) return DATA;
    var n = document.getElementById('tour-data');
    try { DATA = n ? JSON.parse(n.textContent) : {}; } catch (e) { DATA = {}; }
    return DATA;
  }
  function el(tag, cls, txt) {
    var e = document.createElement(tag);
    if (cls) e.className = cls;
    if (txt != null) e.textContent = txt;
    return e;
  }
  function icono(clase) { var i = el('i', 'bi ' + clase); i.setAttribute('aria-hidden', 'true'); return i; }
  function visible(n) {
    if (!n) return false;
    var r = n.getBoundingClientRect(), cs = getComputedStyle(n);
    return r.width > 0 && r.height > 0 && cs.visibility !== 'hidden' && cs.display !== 'none';
  }
  function resolver(sel) {
    if (!sel) return null;
    var lista = Array.isArray(sel) ? sel : [sel];
    for (var i = 0; i < lista.length; i++) {
      var n; try { n = document.querySelector(lista[i]); } catch (e) { n = null; }
      if (n && visible(n)) return n;
    }
    return null;
  }
  function menuLateral() { return document.getElementById('appSidebar'); }
  function menuEsDrawer() { var m = menuLateral(); return !!m && getComputedStyle(m).position === 'fixed'; }
  function abrirMenu(abrir) {
    if (!menuEsDrawer()) return;
    var m = menuLateral(), o = document.getElementById('sidebarOverlay');
    m.classList.toggle('open', abrir);
    if (o) o.classList.toggle('open', abrir);
  }

  function construir() {
    if (root) return;
    root = el('div', 'tour-root'); root.hidden = true;
    root.setAttribute('role', 'dialog'); root.setAttribute('aria-modal', 'true'); root.setAttribute('aria-labelledby', 'tourT');
    root.appendChild(el('div', 'tour-shield'));
    hole = el('div', 'tour-hole'); root.appendChild(hole);
    tip = el('div', 'tour-tip'); tip.tabIndex = -1;
    tip.appendChild(el('span', 'tour-arrow'));
    var x = el('button', 'tour-x'); x.type = 'button'; x.setAttribute('aria-label', 'Cerrar'); x.appendChild(icono('bi-x-lg'));
    x.addEventListener('click', function () { cerrar(false); });
    var cab = el('div', 'tour-hd');
    var chip = el('span', 'tour-chip'); cab.appendChild(chip);
    var t = el('div', 'tour-t'); t.id = 'tourT'; cab.appendChild(t);
    var tx = el('div', 'tour-tx');
    var ls = el('div', 'tour-ls');
    var cs = el('div', 'tour-cs');
    var ac = el('button', 'tour-ac'); ac.type = 'button';
    var dots = el('div', 'tour-dots');
    var pie = el('div', 'tour-ft'), n = el('span', 'tour-n'), bt = el('div', 'tour-btns');
    var atras = el('button', 'tour-b'); atras.type = 'button'; atras.appendChild(icono('bi-arrow-left')); atras.appendChild(document.createTextNode(' Atrás'));
    var sig = el('button', 'tour-b pri'); sig.type = 'button';
    atras.addEventListener('click', function () { ir(S.i - 1); });
    sig.addEventListener('click', function () { if (S.i >= S.steps.length - 1) cerrar(true); else ir(S.i + 1); });
    ac.addEventListener('click', function () { var a = S.steps[S.i].accion; cerrar(true); if (a && a.menu) setTimeout(menu, 120); });
    bt.appendChild(atras); bt.appendChild(sig); pie.appendChild(n); pie.appendChild(bt);
    [x, cab, tx, ls, cs, ac, dots, pie].forEach(function (c) { tip.appendChild(c); });
    root.appendChild(tip);
    document.body.appendChild(root);
    root.addEventListener('click', function (e) { e.stopPropagation(); });
  }

  function flecha(dir, r, x, tw, th, y) {
    var a = tip.querySelector('.tour-arrow');
    a.className = 'tour-arrow' + (dir ? ' a-' + dir : '');
    if (!dir || !r) return;
    if (dir === 'b' || dir === 't') {
      var cx = Math.min(Math.max(22, r.left + r.width / 2 - x - 7), tw - 36);
      a.style.left = cx + 'px'; a.style.top = '';
    } else {
      var cy = Math.min(Math.max(22, r.top + r.height / 2 - y - 7), th - 36);
      a.style.top = cy + 'px'; a.style.left = '';
    }
  }

  function posicionar() {
    if (!S) return;
    var vw = window.innerWidth, vh = window.innerHeight, m = 12;
    var r = S.el ? S.el.getBoundingClientRect() : null;
    var tw = tip.offsetWidth, th = tip.offsetHeight, x, y, dir = null;
    if (!r) {
      hole.style.cssText = 'left:' + (vw / 2) + 'px;top:' + (vh / 2) + 'px;width:0;height:0';
      tip.style.left = Math.round(Math.max(m, (vw - tw) / 2)) + 'px';
      tip.style.top = Math.round(Math.max(m, (vh - th) / 2)) + 'px';
      flecha(null);
      return;
    }
    var pad = 6;
    hole.style.cssText = 'left:' + (r.left - pad) + 'px;top:' + (r.top - pad) + 'px;width:' + (r.width + pad * 2) + 'px;height:' + (r.height + pad * 2) + 'px';
    var cx = Math.min(Math.max(m, r.left + r.width / 2 - tw / 2), vw - tw - m);
    var gap = 16;
    if (r.height > vh * 0.55 || (esMovil() && r.bottom + gap + th > vh && r.top - gap - th < 0)) {
      x = (vw - tw) / 2; y = vh - th - 16;
    } else if (r.bottom + gap + th <= vh) { x = cx; y = r.bottom + gap + pad; dir = 't'; }
    else if (r.top - gap - th >= 0) { x = cx; y = r.top - gap - th - pad; dir = 'b'; }
    else if (r.right + gap + tw <= vw) { x = r.right + gap + pad; y = Math.min(Math.max(m, r.top), vh - th - m); dir = 'l'; }
    else if (r.left - gap - tw >= 0) { x = r.left - gap - tw - pad; y = Math.min(Math.max(m, r.top), vh - th - m); dir = 'r'; }
    else { x = (vw - tw) / 2; y = vh - th - 16; }
    x = Math.round(Math.max(m, x)); y = Math.round(Math.max(m, y));
    tip.style.left = x + 'px'; tip.style.top = y + 'px';
    flecha(dir, r, x, tw, th, y);
  }
  var raf = 0;
  function pedirPosicion() { cancelAnimationFrame(raf); raf = requestAnimationFrame(posicionar); }

  function llevarAVista(n) {
    if (n.closest('.app-sidebar')) { n.scrollIntoView({ block: 'nearest', behavior: 'instant' }); return; }
    var r = n.getBoundingClientRect(), vh = window.innerHeight;
    var arriba = esMovil() ? 80 : Math.max(90, (vh - Math.min(r.height, vh * 0.55)) / 2 - 60);
    if (r.top < 70 || r.bottom > vh - 20) {
      window.scrollTo({ top: Math.max(0, window.scrollY + r.top - arriba), behavior: 'instant' });
    }
  }

  function pintar(st, i) {
    var T = S.steps.length;
    var chip = tip.querySelector('.tour-chip');
    chip.textContent = '';
    if (st.icono) chip.appendChild(icono(st.icono)); else chip.textContent = String(i + 1);
    chip.classList.toggle('fin', !!st.fin);
    tip.querySelector('.tour-t').textContent = st.t || '';
    tip.querySelector('.tour-tx').textContent = st.x || '';
    var ls = tip.querySelector('.tour-ls'); ls.textContent = '';
    if (st.lista && st.lista.length) {
      var ol = el('ol'); st.lista.forEach(function (l) { ol.appendChild(el('li', null, l)); });
      ls.appendChild(ol); ls.style.display = '';
    } else ls.style.display = 'none';
    var cs = tip.querySelector('.tour-cs'); cs.textContent = '';
    if (st.tip) { cs.appendChild(icono('bi-lightbulb')); cs.appendChild(el('span', null, st.tip)); cs.style.display = ''; }
    else cs.style.display = 'none';
    var ac = tip.querySelector('.tour-ac');
    if (st.accion) { ac.textContent = st.accion.texto; ac.style.display = ''; } else ac.style.display = 'none';
    var dots = tip.querySelector('.tour-dots'); dots.textContent = '';
    if (T <= 12) {
      for (var k = 0; k < T; k++) {
        (function (k) {
          var d = el('button', 'tour-dot' + (k === i ? ' on' : k < i ? ' hecho' : '')); d.type = 'button';
          d.setAttribute('aria-label', 'Ir al paso ' + (k + 1)); d.addEventListener('click', function () { ir(k); });
          dots.appendChild(d);
        })(k);
      }
    } else {
      var b = el('div', 'tour-bar'); var s = el('span'); s.style.width = ((i + 1) / T * 100) + '%'; b.appendChild(s); dots.appendChild(b);
    }
    tip.querySelector('.tour-n').textContent = (i + 1) + ' de ' + T;
    var btns = tip.querySelectorAll('.tour-b'), ant = btns[0], sig = btns[1];
    ant.style.visibility = i === 0 ? 'hidden' : 'visible';
    sig.textContent = '';
    if (i === T - 1) { sig.appendChild(document.createTextNode('Terminar ')); sig.appendChild(icono('bi-check-lg')); }
    else if (i === 0) { sig.appendChild(document.createTextNode('Empezar ')); sig.appendChild(icono('bi-arrow-right')); }
    else { sig.appendChild(document.createTextNode('Siguiente ')); sig.appendChild(icono('bi-arrow-right')); }
    tip.classList.remove('entra'); void tip.offsetWidth; tip.classList.add('entra');
  }

  function ir(i) {
    var st = S.steps[i]; if (!st) return;
    S.i = i;
    if (st.menu) abrirMenu(true); else if (S.menuAbierto) { abrirMenu(false); S.menuAbierto = false; }
    if (st.menu && menuEsDrawer()) S.menuAbierto = true;
    S.el = st.sel ? resolver(st.sel) : null;
    if (S.el) llevarAVista(S.el);
    pintar(st, i);
    root.classList.toggle('sin-foco', !S.el);
    posicionar();
    setTimeout(posicionar, 60);
    tip.querySelectorAll('.tour-b')[1].focus({ preventScroll: true });
  }

  function teclas(e) {
    if (!S) return;
    if (e.key === 'Escape') { e.preventDefault(); cerrar(false); }
    else if (e.key === 'ArrowRight') { e.preventDefault(); if (S.i >= S.steps.length - 1) cerrar(true); else ir(S.i + 1); }
    else if (e.key === 'ArrowLeft') { e.preventDefault(); if (S.i > 0) ir(S.i - 1); }
    else if (e.key === 'Tab') {
      var a = document.activeElement;
      if (!tip.contains(a)) { e.preventDefault(); tip.querySelectorAll('.tour-b')[1].focus(); }
    }
  }

  function cerrar(terminado) {
    if (!S) return;
    var o = S.opts || {};
    if (S.menuAbierto) abrirMenu(false);
    root.hidden = true;
    document.removeEventListener('keydown', teclas, true);
    window.removeEventListener('resize', pedirPosicion);
    window.removeEventListener('scroll', pedirPosicion, true);
    if (o.clave) { try { localStorage.setItem('chz_tour_visto_' + o.clave, '1'); } catch (e) {} }
    S = null;
    if (previo && previo.focus) { try { previo.focus({ preventScroll: true }); } catch (e) {} }
  }

  function start(steps, opts) {
    construir();
    if (S) cerrar(false);
    opts = opts || {};
    var utiles = (steps || []).filter(function (s) { return !s.sel || resolver(s.sel); });
    if (!utiles.length) return false;
    if (opts.final !== false) {
      var guia = opts.tipo === 'guia';
      utiles.push({ t: '¡Listo!', icono: 'bi-check2-circle', fin: true,
        x: guia ? 'Ya sabes cómo hacerlo. Puedes repetir esta guía cuando quieras desde el botón "¿Cómo se usa?".'
                : 'Ya conoces esta parte. Puedes repetir el recorrido cuando quieras desde el botón "¿Cómo se usa?".',
        accion: { texto: 'Ver más tutoriales', menu: true } });
    }
    previo = document.activeElement;
    S = { steps: utiles, i: 0, opts: opts, menuAbierto: false, el: null };
    root.hidden = false;
    document.addEventListener('keydown', teclas, true);
    window.addEventListener('resize', pedirPosicion);
    window.addEventListener('scroll', pedirPosicion, true);
    ir(0);
    return true;
  }

  /* ── Menú de tutoriales ──────────────────────────────────── */
  var dlg;
  function tarjeta(ic, titulo, sub, extra, alClick, href) {
    var b = href ? el('a', 'tm-item') : el('button', 'tm-item');
    if (href) b.href = href; else b.type = 'button';
    var chip = el('span', 'tm-ic'); chip.appendChild(icono(ic));
    var d = el('span', 'tm-txt'); d.appendChild(el('b', null, titulo)); if (sub) d.appendChild(el('small', null, sub));
    if (extra) d.appendChild(el('em', null, extra));
    b.appendChild(chip); b.appendChild(d); b.appendChild(icono(href ? 'bi-box-arrow-up-right tm-go' : 'bi-chevron-right tm-go'));
    if (alClick) b.addEventListener('click', alClick);
    return b;
  }
  function lanzar(fn) { if (dlg && dlg.open) dlg.close(); setTimeout(fn, 80); }

  function menu() {
    var d = leerDatos();
    if (!dlg) {
      dlg = document.createElement('dialog'); dlg.className = 'tour-menu';
      dlg.setAttribute('aria-labelledby', 'tmT');
      document.body.appendChild(dlg);
      dlg.addEventListener('click', function (e) { if (e.target === dlg) dlg.close(); });
    }
    dlg.textContent = '';
    var cab = el('div', 'tm-hd');
    var tt = el('div', 'tm-tt'); var h = el('div', 'tm-t', '¿Cómo se usa esta página?'); h.id = 'tmT';
    tt.appendChild(h); tt.appendChild(el('div', 'tm-sub', 'Elige cómo quieres aprender. Te vamos señalando todo en pantalla.'));
    var x = el('button', 'tm-x'); x.type = 'button'; x.setAttribute('aria-label', 'Cerrar'); x.appendChild(icono('bi-x-lg')); x.addEventListener('click', function () { dlg.close(); });
    cab.appendChild(tt); cab.appendChild(x); dlg.appendChild(cab);
    var cuerpo = el('div', 'tm-body'); dlg.appendChild(cuerpo);

    cuerpo.appendChild(el('div', 'tm-sec', 'Recorrido de esta página'));
    if (d.pagina && d.pagina.length) {
      cuerpo.appendChild(tarjeta('bi-play-circle-fill', 'Conocer esta página', 'Te mostramos cada parte y para qué sirve.', d.pagina.length + ' pasos · 2 minutos',
        function () { lanzar(function () { start(d.pagina, { clave: d.tab, tipo: 'pagina' }); }); }));
    }
    if (d.guias && d.guias.length) {
      cuerpo.appendChild(el('div', 'tm-sec', 'Paso a paso: cómo hacer…'));
      d.guias.forEach(function (g) {
        cuerpo.appendChild(tarjeta('bi-list-check', g.titulo, g.resumen || '', g.pasos.length + ' pasos',
          function () { lanzar(function () { start(g.pasos, { clave: 'guia_' + g.id, tipo: 'guia' }); }); }));
      });
    }
    if (d.general && d.general.length) {
      cuerpo.appendChild(el('div', 'tm-sec', 'Todo el panel'));
      cuerpo.appendChild(tarjeta('bi-signpost-split-fill', 'Qué es cada parte del menú', 'Un vistazo general para ubicarte.', d.general.length + ' pasos',
        function () { lanzar(function () { start(d.general, { clave: 'general', tipo: 'pagina' }); }); }));
    }

    var otras = (d.todas || []).filter(function (g) { return g.tab !== d.tab; });
    if (otras.length) {
      cuerpo.appendChild(el('div', 'tm-sec', 'Cómo hacer… en otras páginas'));
      otras.forEach(function (g) {
        cuerpo.appendChild(tarjeta('bi-lightbulb', g.titulo, 'Se abre en: ' + g.tab_titulo, null, null,
          '?tab=' + encodeURIComponent(g.tab) + '&guia=' + encodeURIComponent(g.id)));
      });
    }
    dlg.showModal();
  }

  /* ── Arranque automático por enlace y aviso de primera vez ── */
  function iniciar() {
    var d = leerDatos(); if (!d || !d.tab) return;
    var q = new URLSearchParams(location.search), arrancar = null;
    if (q.get('guia')) {
      var g = (d.guias || []).filter(function (x) { return x.id === q.get('guia'); })[0];
      if (g) arrancar = function () { start(g.pasos, { clave: 'guia_' + g.id, tipo: 'guia' }); };
    } else if (q.get('tour') === '1' && d.pagina && d.pagina.length) {
      arrancar = function () { start(d.pagina, { clave: d.tab, tipo: 'pagina' }); };
    }
    if (arrancar) {
      q.delete('guia'); q.delete('tour');
      history.replaceState(null, '', location.pathname + (q.toString() ? '?' + q.toString() : ''));
      setTimeout(arrancar, 350);
      return;
    }
    var visto = false; try { visto = !!localStorage.getItem('chz_tour_visto_' + d.tab); } catch (e) {}
    var cab = document.querySelector('.adm-hd, .page-hd');
    if (visto || !cab || !d.pagina || !d.pagina.length) return;
    var b = el('aside', 'tour-nudge'); b.setAttribute('role', 'region'); b.setAttribute('aria-label', 'Recorrido de esta página');
    var ic = el('span', 'tn-ic'); ic.appendChild(icono('bi-compass')); b.appendChild(ic);
    var tx = el('div', 'tn-tx'); tx.appendChild(el('b', null, '¿Primera vez en esta página?'));
    tx.appendChild(el('span', null, 'Te la mostramos paso a paso: qué es cada cosa y cómo se usa.'));
    b.appendChild(tx);
    var si = el('button', 'tour-b pri'); si.type = 'button'; si.textContent = 'Ver el recorrido';
    var no = el('button', 'tour-b'); no.type = 'button'; no.textContent = 'Ahora no';
    function quitar() { try { localStorage.setItem('chz_tour_visto_' + d.tab, '1'); } catch (e) {} b.remove(); }
    si.addEventListener('click', function () { quitar(); start(d.pagina, { clave: d.tab, tipo: 'pagina' }); });
    no.addEventListener('click', quitar);
    var bs = el('div', 'tn-bt'); bs.appendChild(si); bs.appendChild(no); b.appendChild(bs);
    cab.parentNode.insertBefore(b, cab.nextSibling);
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', iniciar); else iniciar();

  window.ChzTour = { start: start, menu: menu, close: function () { cerrar(false); } };
})();
