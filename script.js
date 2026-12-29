/* Portfólio V3 — interações. Sem bibliotecas. Tudo continua legível sem este arquivo. */
(function () {
  'use strict';
  var doc = document.documentElement;
  var calmo = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var temIO = 'IntersectionObserver' in window;
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  function observar(el, entra, sai, op) {
    if (!temIO) { entra(); return; }
    new IntersectionObserver(function (es) { es.forEach(function (e) { e.isIntersecting ? entra(e) : sai && sai(e); }); }, op || { threshold: 0.35 }).observe(el);
  }

  /* ---------- Topo, progresso e menu ---------- */
  var topbar = $('.topbar'), progresso = $('.progress'), menu = $('.menu-toggle');
  function rolou() {
    var y = window.scrollY, max = doc.scrollHeight - window.innerHeight;
    topbar.classList.toggle('scrolled', y > 40);
    progresso.style.transform = 'scaleX(' + (max > 0 ? y / max : 0) + ')';
  }
  window.addEventListener('scroll', rolou, { passive: true });
  rolou();
  function abrir(sim) { topbar.classList.toggle('nav-open', sim); menu.setAttribute('aria-expanded', sim); }
  menu.addEventListener('click', function () { abrir(!topbar.classList.contains('nav-open')); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && topbar.classList.contains('nav-open')) { abrir(false); menu.focus(); } });
  $$('.topbar nav a').forEach(function (a) { a.addEventListener('click', function () { abrir(false); }); });

  var links = {};
  $$('.topbar nav a[href^="#"], .caso__toc a').forEach(function (a) { links[a.getAttribute('href').slice(1)] = a; });
  Object.keys(links).forEach(function (id) {
    var s = document.getElementById(id);
    if (s && temIO) observar(s, function () { Object.keys(links).forEach(function (k) { links[k].classList.toggle('active', k === id); }); }, null, { rootMargin: '-45% 0px -50% 0px' });
  });

  /* Selo e "não indexar" só na prévia; a versão publicada nunca os mostra. */
  if (/portfolio-v3/.test(location.pathname) || /claude|^(localhost|127\.0\.0\.1)$/.test(location.hostname)) {
    var selo = document.createElement('p');
    selo.className = 'beta'; selo.textContent = document.body.dataset.beta || 'Beta';
    $('.brand').insertAdjacentElement('afterend', selo);
    var robo = document.createElement('meta'); robo.name = 'robots'; robo.content = 'noindex, nofollow'; document.head.appendChild(robo);
  }

  /* ---------- Descoberta pela rolagem ---------- */
  var alvos = $$('.secao h2, .intro, .sobre > *, .produto .ficha, .ficha--linha > div, .numeros p, .matriz:not(.capa .matriz), .traj, .empresa, .proj__t, .proj__v, .trio > article, .acad__v, .acad__t, .app, .skill, .soft article, .edu li, .volunt li, .alem article, .lado > *, .filme, .pe--custo');
  var seguidos = new Map();
  alvos.forEach(function (el) {
    var n = seguidos.get(el.parentNode) || 0; seguidos.set(el.parentNode, n + 1);
    el.classList.add('surge'); el.style.setProperty('--d', Math.min(n, 4) * 0.07 + 's');
  });
  if (temIO && !calmo) {
    var io = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }); }, { threshold: 0.08, rootMargin: '0px 0px -30px 0px' });
    alvos.forEach(function (el) { io.observe(el); });
  } else alvos.forEach(function (el) { el.classList.add('in'); });

  /* Luzes e engrenagens param quando saem da tela */
  $$('.hero, .contato').forEach(function (el) { observar(el, function () { el.classList.remove('fora'); }, function () { el.classList.add('fora'); }, { threshold: 0 }); });

  /* Contador do Meridian */
  $$('[data-conta]').forEach(function (b) {
    var final = b.textContent, n = +b.dataset.conta, feito = false;
    if (calmo || !temIO) return;
    observar(b, function () {
      if (feito) return; feito = true;
      var t0 = performance.now();
      (function passo(t) {
        var k = Math.min(1, (t - t0) / 1400), v = Math.round(n * (1 - Math.pow(1 - k, 3)));
        b.textContent = k < 1 ? v.toLocaleString(doc.lang) : final;
        if (k < 1) requestAnimationFrame(passo);
      })(t0);
    });
  });

  /* ---------- Meridian: automação supervisionada ---------- */
  $$('[data-console]').forEach(function (c) {
    var t = c.dataset, bt = $('.console__pe .btn', c), msg = $('.console__pe p', c), trs = $$('tbody tr', c), fase = 0, timers = [];
    var original = trs.map(function (r) { return $('[data-serv]', r).textContent; });
    function no(k) { $$('.nos li', c).forEach(function (l) { l.classList.toggle('on', l.dataset.no === k); }); }
    function st(r, txt, cls) { var s = $('.st', r); s.textContent = txt; s.className = 'st ' + (cls || ''); }
    function botao(txt, preso) { bt.textContent = txt; preso ? bt.setAttribute('aria-disabled', 'true') : bt.removeAttribute('aria-disabled'); }
    function zerar() {
      timers.forEach(clearTimeout); timers = []; fase = 0; no('excel');
      trs.forEach(function (r, i) { $('[data-serv]', r).textContent = original[i]; r.dataset.ok = original[i] === '—' ? '0' : '1'; r.classList.remove('roda'); st(r, t.s0); });
      msg.textContent = t.ini; botao(t.b0);
    }
    function conferir() {
      fase = 1; no('meridian');
      trs.forEach(function (r) {
        if (r.dataset.ok === '1') { st(r, t.s1, 'ok'); return; }
        st(r, t.s2, 'falta');
        var b = document.createElement('button'); b.type = 'button'; b.textContent = t.corrige;
        b.setAttribute('aria-label', t.corrige + ' ' + $('th', r).textContent);
        b.addEventListener('click', function () { $('[data-serv]', r).textContent = t.corrigido; r.dataset.ok = '1'; st(r, t.s1, 'ok'); msg.textContent = t.todas; bt.focus(); });
        $('[data-serv]', r).replaceChildren(b);
      });
      msg.textContent = t.falta; botao(t.b1);
    }
    function executar() {
      fase = 2; no('sap'); msg.textContent = t.roda; botao(t.b2, true);
      var fila = trs.filter(function (r) { return r.dataset.ok === '1'; });
      trs.forEach(function (r) { if (r.dataset.ok !== '1') { $('[data-serv]', r).textContent = '—'; st(r, t.s5, 'falta'); } });
      var espera = calmo ? 0 : 750;
      fila.forEach(function (r, i) {
        timers.push(setTimeout(function () { r.classList.add('roda'); st(r, t.s3, 'vai'); }, i * espera));
        timers.push(setTimeout(function () { r.classList.remove('roda'); st(r, t.s4, 'ok'); }, (i + 1) * espera));
      });
      timers.push(setTimeout(function () { fase = 3; msg.textContent = fila.length === trs.length ? t.fim4 : t.fim3; botao(t.b3); }, fila.length * espera + 60));
    }
    bt.addEventListener('click', function () { [conferir, executar, function () {}, zerar][fase](); });
    no('excel');
  });

  /* ---------- Torno: uma linha de código, um movimento ---------- */
  $$('[data-torno]').forEach(function (box) {
    var X0 = 245, PX = 7, FATIAS = 90, CY = 150;
    var peca = $('[data-peca]', box), carro = $('[data-carro]', box), base = $('[data-base]', box), svg = $('svg[role=img]', box), codigo = $('[data-codigo]', box), serial = $('[data-serial]', box);
    var linhas = $$('li', codigo), dx = $('[data-x]', box), dz = $('[data-z]', box), bRoda = $('[data-b=roda]', box);
    var raio, x, z, i, rodando = false, visivel = false, ocupado = false, corrida = 0, tocou = false, log;
    var virgula = function (v) { return v.toLocaleString(doc.lang, { minimumFractionDigits: 1, maximumFractionDigits: 1 }); };
    function no(k) { $$('.nos li', box).forEach(function (l) { l.classList.toggle('on', l.dataset.no === k); }); }
    function desenhar() {
      var cima = '', baixo = '';
      for (var k = 0; k < FATIAS; k++) {
        var a = X0 + k * PX / 2, b = a + PX / 2, r = raio[k];
        cima += 'L' + a + ' ' + (CY - r) + 'L' + b + ' ' + (CY - r);
        baixo = 'L' + b + ' ' + (CY + r) + 'L' + a + ' ' + (CY + r) + baixo;
      }
      peca.setAttribute('d', 'M' + (cima + baixo).slice(1) + 'Z');
    }
    function posicionar() { carro.setAttribute('transform', 'translate(' + (X0 - z * PX) + ' ' + (CY + x / 2 * 5) + ')'); base.setAttribute('transform', 'translate(' + (X0 - z * PX) + ' 0)'); dx.textContent = 'Ø ' + virgula(x); dz.textContent = virgula(z); }
    function cortar() {
      var r = x / 2 * 5, mudou = false;
      for (var k = 0; k < FATIAS; k++) if ((k + 1) / 2 <= -z + 0.01 && raio[k] > r) { raio[k] = r; mudou = true; }
      if (mudou) desenhar();
      return mudou;
    }
    function escrever(s) { log.push(s); serial.textContent = log.slice(-40).join('\n'); serial.scrollTop = serial.scrollHeight; }
    function esperar(ms) { return new Promise(function (r) { setTimeout(r, calmo ? 0 : ms); }); }
    function mover(nx, nz, corte, eu) {
      var ax = x, az = z, d = Math.max(Math.abs(nz - az), Math.abs(nx - ax) / 2), dur = calmo ? 0 : Math.max(180, d * (corte ? 62 : 24)), t0 = performance.now();
      return new Promise(function (fim) {
        (function q(t) {
          if (eu !== corrida) return fim();
          var k = dur ? Math.min(1, Math.max(0, (t - t0) / dur)) : 1;
          x = ax + (nx - ax) * k; z = az + (nz - az) * k; posicionar();
          if (corte) svg.classList.toggle('corta', cortar() && k < 1);
          k < 1 ? requestAnimationFrame(q) : fim();
        })(t0);
      });
    }
    async function linha() {
      if (ocupado || i >= linhas.length) return;
      ocupado = true;
      var eu = corrida, txt = linhas[i].textContent, m = { X: x, Z: z };
      linhas.forEach(function (l, k) { l.classList.toggle('on', k === i); });
      codigo.scrollTop = linhas[i].offsetTop - 60;
      no('py'); escrever('→ ' + txt); await esperar(170); if (eu !== corrida) return;
      no('serial'); await esperar(130); if (eu !== corrida) return;
      no('ino'); await esperar(170); if (eu !== corrida) return;
      no('motor'); svg.classList.add('liga');
      txt.replace(/([XZ])(-?\d+)/g, function (_t, e, v) { m[e] = +v; });
      if (txt[0] === 'T') await esperar(450); else await mover(m.X, m.Z, txt.indexOf('G01') === 0, eu);
      if (eu !== corrida) return;
      escrever('← ' + (txt[0] === 'T' ? 'Ferramenta 1 definida' : 'Ok')); no('serial'); await esperar(150);
      if (eu !== corrida) return;
      i++; ocupado = false;
      if (i >= linhas.length) { rodando = false; svg.classList.remove('liga'); no(''); rotulo(); }
      else if (rodando && visivel) linha(); else svg.classList.remove('liga');
    }
    function rotulo() { bRoda.textContent = rodando ? box.dataset.pausa : i > 0 && i < linhas.length ? box.dataset.segue : box.dataset.roda; }
    function zerar() {
      corrida++; ocupado = rodando = false; i = 0; x = 40; z = 5; log = []; raio = []; serial.textContent = '';
      for (var k = 0; k < FATIAS; k++) raio.push(75);
      svg.classList.remove('liga', 'corta'); linhas.forEach(function (l) { l.classList.remove('on'); }); codigo.scrollTop = 0;
      no(''); desenhar(); posicionar(); rotulo();
    }
    function rodar() { if (i >= linhas.length) zerar(); rodando = true; rotulo(); linha(); }
    bRoda.addEventListener('click', function () { tocou = true; if (rodando) { rodando = false; rotulo(); } else rodar(); });
    $('[data-b=passo]', box).addEventListener('click', function () { tocou = true; rodando = false; if (i >= linhas.length) zerar(); rotulo(); linha().then(rotulo); });
    $('[data-b=zera]', box).addEventListener('click', function () { tocou = true; zerar(); });
    zerar();
    observar($('.sim-torno__m', box), function () { visivel = true; if (rodando) linha(); else if (!tocou && !calmo) { tocou = true; rodar(); } }, function () { visivel = false; }, { threshold: 0.4 });
  });

  /* ---------- Comparadores ---------- */
  $$('.comp').forEach(function (c) { var r = $('input', c); function p() { c.style.setProperty('--p', r.value + '%'); } r.addEventListener('input', p); p(); });

  /* ---------- Calendário: mostra o balanceamento uma vez ---------- */
  $$('[data-cal]').forEach(function (c) {
    var rs = $$('input', c), mexeu = false;
    rs.forEach(function (r) { r.addEventListener('change', function () { mexeu = true; }); });
    if (calmo || !temIO) return;
    observar($('.cal__g', c), function () { if (!mexeu) { mexeu = true; setTimeout(function () { if (rs[0].checked) rs[1].checked = true; }, 1300); } }, null, { threshold: 0.7 });
  });

  /* ---------- Dosador ---------- */
  $$('[data-dosador]').forEach(function (d) {
    var bt = $('.btn', d), lis = $$('.dosador__e li', d), ts = [];
    function etapa(n) { d.dataset.etapa = n; lis.forEach(function (l, k) { l.classList.toggle('on', k === n); }); d.classList.toggle('toca', n === 3); }
    bt.addEventListener('click', function () {
      ts.forEach(clearTimeout); ts = []; etapa(0);
      [1, 2, 3].forEach(function (n) { ts.push(setTimeout(function () { etapa(n); }, n * (calmo ? 900 : 1400))); });
    });
  });

  /* ---------- Filtros do índice ---------- */
  var itens = $$('.indice > li'), filtros = $$('[data-filtro]'), total = $('.filtros__n');
  function filtrar(f) {
    var n = 0;
    itens.forEach(function (l) { l.hidden = f !== 'todos' && l.dataset.cats.split(' ').indexOf(f) < 0; if (!l.hidden) n++; });
    filtros.forEach(function (b) { b.setAttribute('aria-pressed', b.dataset.filtro === f); });
    total.textContent = n + ' ' + (n === 1 ? total.dataset.um : total.dataset.n);
  }
  filtros.forEach(function (b) { b.addEventListener('click', function () { filtrar(b.dataset.filtro); }); });
  if (itens.length) filtrar('todos');

  /* ---------- Vídeo: usa o primeiro arquivo que existir em media/ ---------- */
  $$('[data-media]').forEach(function (fig) {
    var alvo = $('.media-slot__content', fig) || $('div', fig), procurou = false;
    function pronto(el) { alvo.replaceChildren(el); fig.hidden = false; fig.classList.add('has-media'); }
    function tentar(k) {
      var ext = ['mp4', 'webm', 'gif', 'webp'][k]; if (!ext) return;
      var video = k < 2, el = document.createElement(video ? 'video' : 'img');
      if (video) { el.muted = el.loop = el.playsInline = el.controls = true; el.preload = 'metadata'; el.setAttribute('aria-label', fig.dataset.label); } else el.alt = fig.dataset.label;
      el.addEventListener(video ? 'loadedmetadata' : 'load', function () { pronto(el); if (video && !calmo) el.play().catch(function () {}); }, { once: true });
      el.addEventListener('error', function () { tentar(k + 1); }, { once: true });
      el.src = fig.dataset.media + '.' + ext;
    }
    observar(fig.hidden ? fig.parentNode : fig, function () { if (!procurou) { procurou = true; tentar(0); } }, null, { threshold: 0 });
  });

  /* ---------- Janelas de CAD e de código ---------- */
  $$('[data-cad]').forEach(function (c) {
    $$('.cad__tab', c).forEach(function (t) {
      t.addEventListener('click', function () {
        $$('.cad__stage', c).forEach(function (s) { s.classList.toggle('is-active', s.dataset.stage === t.dataset.go); });
        $$('.cad__tab', c).forEach(function (o) { o.classList.toggle('is-active', o === t); o.setAttribute('aria-pressed', o === t); });
      });
    });
  });
  var CHAVE = /^(import|def|return|for|in|while|if|else|void|String|int|from|global|True|False)$/;
  $$('[data-code]').forEach(function (box) {
    $$('.code__src', box).forEach(function (cod) {
      var re = /(#.*|\/\/.*)|("[^"]*"|'[^']*')|(\b\d+\b)|([A-Za-z_]\w*)(?=\s*\()|([A-Za-z_]\w*)|([\s\S])/g, m, txt = cod.textContent, frag = document.createDocumentFragment();
      while ((m = re.exec(txt))) {
        var s = document.createElement('span'), p = m[4] || m[5];
        s.className = m[1] ? 'tk-c' : m[2] ? 'tk-s' : m[3] ? 'tk-n' : p && CHAVE.test(p) ? 'tk-k' : m[4] ? 'tk-f' : /^(Serial|arduino|serial)$/.test(p || '') ? 'tk-t' : '';
        s.textContent = m[0]; frag.appendChild(s);
      }
      cod.replaceChildren(frag);
    });
    $$('.code__tab', box).forEach(function (t, k) {
      t.addEventListener('click', function () {
        $$('.code__src', box).forEach(function (s, j) { s.hidden = j !== k; });
        $$('.code__tab', box).forEach(function (o) { o.classList.toggle('is-active', o === t); o.setAttribute('aria-pressed', o === t); });
      });
    });
    var term = $('[data-term]', box);
    term.innerHTML = '<span class="term-out">→ G00 X10 Z0</span>\n<span class="term-in">← Ok</span>\n<span class="term-out">→ G01 X8 Z-20</span>\n<span class="term-in">← Ok</span>';
  });

  /* ---------- Ampliar imagens ---------- */
  var dlg = null;
  document.addEventListener('click', function (e) {
    var b = e.target.closest('[data-zoom]'); if (!b) return;
    if (!dlg) {
      dlg = document.createElement('dialog'); dlg.className = 'lightbox';
      dlg.innerHTML = '<button class="lightbox__close" type="button">×</button><img alt="">';
      dlg.firstChild.setAttribute('aria-label', document.body.dataset.close);
      dlg.addEventListener('click', function (ev) { if (ev.target === dlg || ev.target === dlg.firstChild) dlg.close(); });
      document.body.appendChild(dlg);
    }
    dlg.lastChild.src = b.dataset.zoom; dlg.lastChild.alt = $('img', b).alt; dlg.setAttribute('aria-label', dlg.lastChild.alt);
    dlg.showModal();
  });

  /* ---------- Valor de cada semana no estudo de caso ---------- */
  $$('[data-dicas]').forEach(function (g) {
    var dica = document.createElement('div'); dica.className = 'dica'; dica.hidden = true; dica.setAttribute('aria-hidden', 'true'); document.body.appendChild(dica);
    g.addEventListener('pointermove', function (e) {
      var i = e.target.closest('[data-dica]'); dica.hidden = !i; if (!i) return;
      dica.textContent = i.dataset.dica; dica.style.left = Math.min(e.clientX + 12, window.innerWidth - dica.offsetWidth - 8) + 'px'; dica.style.top = e.clientY - 40 + 'px';
    });
    g.addEventListener('pointerleave', function () { dica.hidden = true; });
  });
})();
