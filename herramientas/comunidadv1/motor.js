(function () {
  "use strict";
  var doc = document.documentElement;
  doc.classList.add('js');
  var sl = [].slice.call(document.querySelectorAll('.sl'));
  var avance = document.querySelector('.avance');
  var movil = window.matchMedia('(max-width: 720px)').matches;
  var actual = -1, giro = [], cursorT;
  var vidDone = null, figura = null, qkT = 0;   /* video de pantalla: el que ya se vio · la pantalla cuyo video está en la capa · último toque */

  /* videos: se cargan el de la pantalla y el de la siguiente; solo suena (mudo) el que se ve */
  function cargar(s) {
    if (!s) return;
    [].forEach.call(s.querySelectorAll('video'), function (v) {
      if (v.src || v.hasAttribute('data-k')) return;   /* los videos con sonido de pantalla (data-k) no precargan: solo el cartel; el archivo se pide al reproducir */
      v.src = (movil && v.getAttribute('data-m')) || v.getAttribute('data-src');
      if (!v.controls) v.muted = true;
      v.preload = 'auto';
    });
    [].forEach.call(s.querySelectorAll('.giro img,.pases img'), function (im) { im.loading = 'eager'; });
  }
  function fsNow() { return document.fullscreenElement || document.webkitFullscreenElement || null; }
  function video(s, si) {
    if (!s) return;
    [].forEach.call(s.querySelectorAll('video'), function (v) {
      if (si) { if (v.controls || v.hasAttribute('data-k')) return; var p = v.play(); if (p) p.catch(function () {}); }   /* los videos con sonido arrancan con su botón */
      else {
        v.pause();
        if (v.hasAttribute('data-k') && !fsNow()) { s.classList.remove('playing'); v.controls = false; }
      }
    });
  }

  /* cifras que cuentan al entrar (conservan prefijo, sufijo y separadores es-AR) */
  function contar(s) {
    [].forEach.call(s.querySelectorAll('[data-cuenta]'), function (el) {
      var fin = el.getAttribute('data-fin');
      if (fin === null) { fin = el.textContent; el.setAttribute('data-fin', fin); }
      var m = fin.match(/^([^0-9]*)([0-9][0-9.]*(?:,[0-9]+)?)(.*)$/);
      if (!m || /→| de /.test(fin)) return;
      var dec = (m[2].split(',')[1] || '').length;
      var val = parseFloat(m[2].replace(/\./g, '').replace(',', '.'));
      if (!(val > 9) || /^(19|20)\d\d$/.test(m[2])) return;
      var t0 = null, id = (el._id = (el._id || 0) + 1);
      function paso(t) {
        if (el._id !== id) return;
        if (t0 === null) t0 = t;
        var k = Math.min(1, (t - t0) / 1100), v = val * (1 - Math.pow(1 - k, 3));
        var txt = v.toFixed(dec).split('.');
        if (m[2].indexOf('.') > -1) txt[0] = txt[0].replace(/\B(?=(\d{3})+(?!\d))/g, '.');
        el.textContent = k < 1 ? m[1] + txt.join(',') + m[3] : fin;
        if (k < 1) requestAnimationFrame(paso);
      }
      requestAnimationFrame(paso);
      setTimeout(function () { if (el._id === id) el.textContent = fin; }, 1400);
    });
  }

  /* los cuatro cuadros: giran de a uno y, mientras están del otro lado, pasan sus imágenes */
  function pararGiro() {
    giro.forEach(clearTimeout);
    giro = [];
    [].forEach.call(document.querySelectorAll('.giro'), function (g) { g.classList.remove('vuelta'); });
  }
  function girar(s) {
    var cs = [].slice.call(s.querySelectorAll('.giro'));
    if (!cs.length) return;
    var i = 0;
    function uno() {
      var c = cs[i % cs.length], fotos = c.querySelectorAll('.dorso img'), k = 0;
      var cada = 1500, total = Math.max(2, fotos.length) * cada;
      [].forEach.call(fotos, function (f, n) { f.classList.toggle('on', n === 0); });
      c.classList.add('vuelta');
      for (k = 1; k < fotos.length; k++) {
        (function (k) {
          giro.push(setTimeout(function () {
            [].forEach.call(fotos, function (f, n) { f.classList.toggle('on', n === k); });
          }, 500 + k * cada));
        })(k);
      }
      giro.push(setTimeout(function () { c.classList.remove('vuelta'); }, 500 + total));
      giro.push(setTimeout(function () { i++; uno(); }, 1100 + total));
    }
    giro.push(setTimeout(uno, 900));
  }

  /* #16: las obras van pasando; se marcan su punto en el mapa y su renglón */
  var obraT;
  function obra(s, k) {
    var unas = s.querySelectorAll('.obra .una');
    if (!unas.length) return;
    var p = unas[k % unas.length].getAttribute('data-p');
    [].forEach.call(unas, function (u, n) { u.classList.toggle('on', n === k % unas.length); });
    [].forEach.call(s.querySelectorAll('.pin,.leyenda li'), function (e) { e.classList.toggle('act', e.getAttribute('data-p') === p); });
    obraT = setTimeout(function () { obra(s, k + 1); }, 3200);
  }

  /* fotos de fondo: una funde sobre la otra cada 6 s */
  var paseT;
  function pase(s, k) {
    var fs = s.querySelectorAll('.pases img');
    if (!fs.length) return;
    [].forEach.call(fs, function (f, n) { f.classList.toggle('on', n === k % fs.length); });
    paseT = setTimeout(function () { pase(s, k + 1); }, 6000);
  }

  function activar(i) {
    if (i === actual) return;
    var antes = sl[actual];
    actual = i;
    if (vidDone && vidDone !== sl[i]) vidDone = null;
    if (antes) { antes.classList.remove('on'); video(antes, false); [].forEach.call(antes.querySelectorAll('.pases img'), function (f) { f.classList.remove('on'); }); }
    pararGiro();
    clearTimeout(obraT);
    clearTimeout(paseT);
    var s = sl[i];
    s.classList.add('on');
    cargar(s); cargar(sl[i + 1]);
    video(s, true);
    contar(s);
    girar(s);
    obra(s, 0);
    pase(s, 0);
    avance.style.width = (i / (sl.length - 1) * 100) + '%';
    if (history.replaceState) history.replaceState(null, '', i ? '#' + s.getAttribute('data-n') : location.pathname);
  }

  /* la pantalla activa es la que cruza el centro de la ventana */
  var pend = false;
  function mirar() {
    pend = false;
    var medio = window.innerHeight / 2;
    for (var i = 0; i < sl.length; i++) {
      var r = sl[i].getBoundingClientRect();
      if (r.top <= medio && r.bottom > medio) { activar(i); return; }
    }
  }
  window.addEventListener('scroll', function () { if (!pend) { pend = true; requestAnimationFrame(mirar); } }, { passive: true });
  window.addEventListener('resize', mirar);

  function ir(i, ya) {
    i = Math.max(0, Math.min(sl.length - 1, i));
    window.scrollTo({ top: sl[i].getBoundingClientRect().top + window.pageYOffset, behavior: ya ? 'auto' : 'smooth' });
  }

  /* accesos rápidos: teclas 1 a 5 abren una placa o un video encima; la misma tecla, Esc o un clic la cierran
     y la presentación sigue donde estaba */
  var caja = document.getElementById('consulta'), abierta = null;
  function placaDe(k) { return caja.querySelector('.placa[data-k="' + k + '"]'); }
  function cerrar() {
    if (!abierta) return;
    var p = placaDe(abierta), v = p.querySelector('video');
    if (v) { clearTimeout(v._fb); v.pause(); if (v.readyState && (!figura || v.ended)) v.currentTime = 0; }   /* desde una pantalla de video, cerrar a mitad deja el punto: el próximo play lo retoma */
    p.classList.remove('ver', 'on');
    caja.hidden = true;
    abierta = null;
    figura = null;
    video(sl[actual], true);
  }
  function abrir(k, retoma) {
    cerrar();
    var p = placaDe(k);
    if (!p) return;
    abierta = k;
    video(sl[actual], false);
    caja.hidden = false;
    p.classList.add('ver');
    void p.offsetWidth;
    p.classList.add('on');
    var v = p.querySelector('video');
    if (v) {
      var queSrc = (movil && v.getAttribute('data-m')) || v.getAttribute('data-src');
      if (v.getAttribute('src') !== queSrc && !(retoma && v.getAttribute('src'))) v.src = queSrc;
      if (!retoma && v.readyState) v.currentTime = 0;
      v.muted = false;
      var pr = v.play();
      if (pr) pr.catch(function () {});
    }
  }
  caja.addEventListener('click', function (e) { if (e.target.tagName !== 'VIDEO') cerrar(); });
  caja.addEventListener('wheel', function (e) { e.preventDefault(); }, { passive: false });
  [].forEach.call(caja.querySelectorAll('video'), function (v) {
    /* acceso rápido: al terminar se cierra · desde una pantalla de video: al terminar pasa a la pantalla siguiente (v144 de la principal) */
    v.addEventListener('ended', function () { var f = figura; cerrar(); if (f) { vidDone = null; ir(actual + 1); } });
    /* control remoto: el botón central dos veces seguidas cierra y vuelve a la pantalla */
    v.addEventListener('click', function () { if (!figura) return; var n = Date.now(); if (qkT && n - qkT < 450) { qkT = 0; cerrar(); } else qkT = n; });
  });

  /* pantallas de video con sonido (#21 y #25 desde que se agregó el mapa de Vaca Muerta como #20): cartel + botón de play, como en la presentación principal.
     Escritorio: un clic en cualquier parte, Enter, espacio o «siguiente» lo abren en pantalla completa y con sonido (capa de la placa k de accesos rápidos; la pantalla completa es la de la página, como la tecla F);
       dentro: espacio = pausa / sigue · Enter, dos veces seguidas, o Esc = vuelve a la pantalla (en pausa) · «atrás» = vuelve y el próximo «siguiente» lo reproduce de nuevo · «siguiente» / fin del video = pantalla siguiente.
       Si ya se vio o se cerró con Esc, el «siguiente» siguiente avanza.
     Celular: el botón lo reproduce en su lugar y lo pasa a pantalla completa del navegador; al terminar o al salir queda el cartel. */
  var mqCel = window.matchMedia('(max-width: 720px)');
  function empezar(s) {
    if (abierta) return;
    var v = s.querySelector('video[data-k]'), k = v && v.getAttribute('data-k');
    if (!k) return;
    vidDone = s;
    abrir(k, true);
    figura = s;
    var pv = placaDe(k).querySelector('video'), liviano = pv.getAttribute('data-m');
    if (!fsNow() && doc.requestFullscreen) { try { var q = doc.requestFullscreen(); if (q && q.catch) q.catch(function () {}); } catch (err) {} }
    clearTimeout(pv._fb);
    if (liviano) pv._fb = setTimeout(function () {   /* si el 1080p no arranca en 5 s (conexión lenta) se pasa al archivo liviano */
      if (abierta === k && figura === s && pv.readyState < 3 && pv.currentTime < 0.3) {
        pv.src = liviano; try { pv.load(); } catch (err) {}
        var r2 = pv.play(); if (r2) r2.catch(function () {});
      }
    }, 5000);
  }
  [].forEach.call(sl, function (s) {
    var v = s.querySelector('video[data-k]');
    if (!v) return;
    var wasFs = false;
    function enSitio() {
      if (!v.getAttribute('src')) v.src = v.getAttribute('data-m') || v.getAttribute('data-src');
      v.muted = false; v.controls = true; s.classList.add('playing');
      var r = v.play();
      if (r && r.catch) r.catch(function () { s.classList.remove('playing'); v.controls = false; });
      var rq = v.requestFullscreen || v.webkitRequestFullscreen;
      try { var fp = rq ? rq.call(v) : (v.webkitEnterFullscreen && v.webkitEnterFullscreen()); if (fp && fp.catch) fp.catch(function () {}); } catch (err) {}
    }
    s.addEventListener('click', function (e) {
      if (e.target.closest && e.target.closest('a')) return;
      if (mqCel.matches) { if (e.target.closest && e.target.closest('.play')) enSitio(); return; }
      empezar(s);
    });
    v.addEventListener('ended', function () {
      var d = document, x = d.exitFullscreen || d.webkitExitFullscreen;
      if (fsNow() === v && x) { try { var q = x.call(d); if (q && q.catch) q.catch(function () {}); } catch (err) {} }
      else if (v.webkitDisplayingFullscreen && v.webkitExitFullscreen) v.webkitExitFullscreen();
      s.classList.remove('playing'); v.controls = false; v.currentTime = 0;
    });
    function fsChange() {   /* al volver a la presentación: en pausa y con su botón */
      var on = fsNow() === v;
      if (wasFs && !on) { if (!v.paused) v.pause(); s.classList.remove('playing'); v.controls = false; }
      wasFs = on;
    }
    document.addEventListener('fullscreenchange', fsChange);
    document.addEventListener('webkitfullscreenchange', fsChange);
  });

  /* teclado y pasadores de diapositivas */
  var meta = -1, metaT;
  window.addEventListener('keydown', function (e) {
    if (e.metaKey || e.ctrlKey || e.altKey) return;
    var k = e.key, d = 0;
    if (/^[1-5]$/.test(k)) {
      e.preventDefault();
      if (!e.repeat) { if (abierta === k) cerrar(); else abrir(k); }
      return;
    }
    if (abierta && figura && k !== 'f' && k !== 'F') {
      var fv = placaDe(abierta).querySelector('video');
      e.preventDefault();
      if (e.repeat) return;
      if (k === 'Escape') cerrar();
      else if (k === 'ArrowRight' || k === 'ArrowDown' || k === 'PageDown') { cerrar(); vidDone = null; ir(actual + 1); }
      else if (k === 'ArrowLeft' || k === 'ArrowUp' || k === 'PageUp' || k === 'Backspace') { vidDone = null; cerrar(); }
      else if (k === ' ') { if (fv.paused) { var p1 = fv.play(); if (p1) p1.catch(function () {}); } else fv.pause(); }
      else if (k === 'Enter' || k === 'MediaPlayPause' || k === 'Select' || k === 'Execute') {
        var n = Date.now();
        if (qkT && n - qkT < 450) { qkT = 0; cerrar(); }
        else { qkT = n; if (fv.paused) { var p2 = fv.play(); if (p2) p2.catch(function () {}); } else fv.pause(); }
      }
      return;
    }
    if (abierta && k !== 'f' && k !== 'F') {
      var v = placaDe(abierta).querySelector('video');
      if (v && (k === ' ' || k === 'Enter')) { e.preventDefault(); if (v.paused) v.play(); else v.pause(); }
      else if (/^(Escape|Enter| |Backspace|Arrow|Page|Home|End)/.test(k)) { e.preventDefault(); cerrar(); }
      return;
    }
    if (k === 'ArrowDown' || k === 'ArrowRight' || k === 'PageDown' || (k === ' ' && !e.shiftKey) || k === 'Enter') {
      d = 1;
      if (!e.repeat && !mqCel.matches) {   /* en una pantalla con video, «siguiente» lo reproduce; el «siguiente» que sigue avanza */
        var ts = sl[meta < 0 ? actual : meta];
        if (ts && ts.querySelector('video[data-k]') && vidDone !== ts) { e.preventDefault(); empezar(ts); return; }
      }
    }
    else if (k === 'ArrowUp' || k === 'ArrowLeft' || k === 'PageUp' || (k === ' ' && e.shiftKey) || k === 'Backspace') d = -1;
    else if (k === 'Home') { e.preventDefault(); ir(0); return; }
    else if (k === 'End') { e.preventDefault(); ir(sl.length - 1); return; }
    else if (k === 'f' || k === 'F') {
      if (document.fullscreenElement) document.exitFullscreen();
      else if (doc.requestFullscreen) doc.requestFullscreen();
      return;
    } else return;
    e.preventDefault();
    meta = (meta < 0 ? actual : meta) + d;
    meta = Math.max(0, Math.min(sl.length - 1, meta));
    ir(meta);
    clearTimeout(metaT);
    metaT = setTimeout(function () { meta = -1; }, 700);
  });

  window.addEventListener('mousemove', function () {
    doc.classList.remove('cursor-off');
    clearTimeout(cursorT);
    cursorT = setTimeout(function () { if (document.fullscreenElement) doc.classList.add('cursor-off'); }, 2000);
  });
  document.addEventListener('visibilitychange', function () { video(sl[actual], !document.hidden); });

  /* entrada directa con #NN */
  var h = parseInt(location.hash.slice(1), 10);
  if (h > 1 && h <= sl.length) {
    var ira = function () { ir(h - 1, true); mirar(); };
    ira();
    window.addEventListener('load', ira);
  } else mirar();
})();
