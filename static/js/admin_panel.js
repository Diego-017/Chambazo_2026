/* Panel de administrador: confirmaciones, protección contra doble clic y filtro rápido. */
(function () {
  'use strict';
  var dlg, pendiente = null;

  function crearDialogo() {
    dlg = document.createElement('dialog');
    dlg.className = 'adm-dlg';
    dlg.setAttribute('aria-labelledby', 'admDlgT');
    dlg.innerHTML = '<form method="dialog" class="adm-dlg-b"><h3 id="admDlgT"></h3><p id="admDlgP"></p>' +
      '<div class="adm-dlg-f"><button type="button" class="adm-btn" id="admDlgNo">Cancelar</button>' +
      '<button type="button" class="adm-btn" id="admDlgSi">Sí, continuar</button></div></form>';
    document.body.appendChild(dlg);
    dlg.querySelector('#admDlgNo').addEventListener('click', function () { pendiente = null; dlg.close(); });
    dlg.querySelector('#admDlgSi').addEventListener('click', function () {
      var f = pendiente; pendiente = null; dlg.close();
      if (f) { f.dataset.admOk = '1'; bloquear(f); f.submit(); }
    });
  }

  function bloquear(form) {
    form.querySelectorAll('button[type=submit],button:not([type])').forEach(function (b) {
      b.disabled = true; b.setAttribute('aria-busy', 'true');
    });
  }

  document.addEventListener('submit', function (e) {
    var f = e.target;
    if (!f.matches || !f.matches('.adm form, form.adm-form, form[data-confirm]')) return;
    if (f.dataset.admOk === '1') return;
    var msg = f.getAttribute('data-confirm');
    if (!msg) { bloquear(f); return; }            // sin confirmación: solo evita doble clic
    e.preventDefault();
    if (!dlg) crearDialogo();
    pendiente = f;
    dlg.querySelector('#admDlgT').textContent = f.getAttribute('data-confirm-title') || '¿Estás seguro?';
    dlg.querySelector('#admDlgP').textContent = msg;
    var si = dlg.querySelector('#admDlgSi');
    si.textContent = f.getAttribute('data-confirm-ok') || 'Sí, continuar';
    si.className = 'adm-btn ' + (f.getAttribute('data-tone') === 'danger' ? 'adm-btn-danger' : 'adm-btn-ok');
    dlg.showModal();
    dlg.querySelector('#admDlgNo').focus();
  }, true);

  // Filtro rápido: <input data-adm-filter="#idLista"> oculta filas que no coinciden
  document.addEventListener('input', function (e) {
    var inp = e.target;
    var sel = inp.getAttribute && inp.getAttribute('data-adm-filter');
    if (!sel) return;
    var q = inp.value.trim().toLowerCase(), lista = document.querySelector(sel);
    if (!lista) return;
    var vistas = 0, filas = lista.querySelectorAll('.adm-row');
    filas.forEach(function (r) {
      var ok = !q || r.textContent.toLowerCase().indexOf(q) !== -1;
      r.hidden = !ok; if (ok) vistas++;
    });
    var cont = document.querySelector('[data-adm-count="' + sel + '"]');
    if (cont) cont.textContent = q ? ('Mostrando ' + vistas + ' de ' + filas.length) : '';
  });
})();
