/* Portfólio — interações e animações */
(function () {
  var doc = document.documentElement;
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var topbar = document.querySelector('.topbar');
  var progress = document.querySelector('.progress');

  /* Topbar sólida ao rolar + barra de progresso */
  function onScroll() {
    var y = window.scrollY;
    topbar.classList.toggle('scrolled', y > 40);
    var max = doc.scrollHeight - window.innerHeight;
    if (progress) progress.style.transform = 'scaleX(' + (max > 0 ? y / max : 0) + ')';
  }
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  /* Menu mobile */
  var toggle = document.querySelector('.menu-toggle');
  if (toggle) {
    toggle.addEventListener('click', function () {
      var open = topbar.classList.toggle('nav-open');
      toggle.setAttribute('aria-expanded', open);
    });
    topbar.querySelectorAll('nav a').forEach(function (a) {
      a.addEventListener('click', function () {
        topbar.classList.remove('nav-open');
        toggle.setAttribute('aria-expanded', 'false');
      });
    });
  }

  /* Elementos que aparecem ao rolar */
  var groups = ['.pillars__grid > div', '.section h2', '.section__intro', '.grid-2 > *', '.project',
    '.media-slot', '.studio > *', '.gallery', '.side', '.skill', '.soft article', '.timeline li', '.edu article', '.subhead', '.volunteer', '.contact__inner > *'];
  var targets = [];
  groups.forEach(function (sel) {
    var parentCount = new Map();
    document.querySelectorAll(sel).forEach(function (el) {
      if (el.classList.contains('reveal')) return;
      var n = parentCount.get(el.parentNode) || 0;
      parentCount.set(el.parentNode, n + 1);
      el.classList.add('reveal');
      el.style.setProperty('--d', Math.min(n, 5) * 0.08 + 's');
      targets.push(el);
    });
  });
  if ('IntersectionObserver' in window && !reduce) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
      });
    }, { threshold: 0.12, rootMargin: '0px 0px -40px 0px' });
    targets.forEach(function (el) { io.observe(el); });
  } else {
    targets.forEach(function (el) { el.classList.add('in'); });
  }

  /* Contadores animados */
  var lang = doc.lang || 'pt-BR';
  var fmt = new Intl.NumberFormat(lang);
  var counters = document.querySelectorAll('[data-count]');
  if ('IntersectionObserver' in window && !reduce) {
    var co = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (!e.isIntersecting) return;
        co.unobserve(e.target);
        var el = e.target, end = +el.dataset.count, t0 = null, dur = 1600;
        function step(t) {
          if (!t0) t0 = t;
          var p = Math.min((t - t0) / dur, 1);
          el.textContent = fmt.format(Math.round(end * (1 - Math.pow(1 - p, 3))));
          if (p < 1) requestAnimationFrame(step);
        }
        requestAnimationFrame(step);
      });
    }, { threshold: 0.6 });
    counters.forEach(function (el) { co.observe(el); });
  }

  /* Link ativo no menu */
  var links = {};
  topbar.querySelectorAll('nav a[href^="#"]').forEach(function (a) { links[a.getAttribute('href').slice(1)] = a; });
  if ('IntersectionObserver' in window) {
    var so = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        var a = links[e.target.id];
        if (a && e.isIntersecting) {
          Object.keys(links).forEach(function (k) { links[k].classList.remove('active'); });
          a.classList.add('active');
        }
      });
    }, { rootMargin: '-45% 0px -50% 0px' });
    Object.keys(links).forEach(function (id) { var s = document.getElementById(id); if (s) so.observe(s); });
  }

  /* Espaço do vídeo/GIF: usa o primeiro arquivo que existir em media/ */
  document.querySelectorAll('.media-slot[data-media]').forEach(function (fig) {
    var base = fig.dataset.media;
    var box = fig.querySelector('.media-slot__content');
    var label = fig.dataset.label || '';
    var tries = [
      { type: 'video', src: base + '.mp4' },
      { type: 'video', src: base + '.webm' },
      { type: 'img', src: base + '.gif' },
      { type: 'img', src: base + '.webp' }
    ];
    function next(i) {
      if (i >= tries.length) return;
      var t = tries[i];
      if (t.type === 'video') {
        var v = document.createElement('video');
        v.muted = true; v.loop = true; v.playsInline = true; v.controls = true; v.preload = 'metadata';
        v.setAttribute('aria-label', label);
        if (!reduce) v.autoplay = true;
        v.addEventListener('loadedmetadata', function () { box.replaceChildren(v); fig.classList.add('has-media'); if (!reduce) v.play().catch(function () {}); }, { once: true });
        v.addEventListener('error', function () { next(i + 1); }, { once: true });
        v.src = t.src;
      } else {
        var im = new Image();
        im.alt = label;
        im.onload = function () { box.replaceChildren(im); fig.classList.add('has-media'); };
        im.onerror = function () { next(i + 1); };
        im.src = t.src;
      }
    }
    next(0);
  });
})();

/* =========================================================
   Estúdio do TCC: CAD em etapas, código sendo digitado e lightbox
   ========================================================= */
(function () {
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var hasIO = 'IntersectionObserver' in window;

  function whenVisible(el, onIn, onOut) {
    if (!hasIO) { onIn(); return; }
    new IntersectionObserver(function (entries) {
      entries.forEach(function (e) { e.isIntersecting ? onIn() : (onOut && onOut()); });
    }, { threshold: 0.35 }).observe(el);
  }

  /* --- Janela CAD: alterna etapas --- */
  document.querySelectorAll('[data-cad]').forEach(function (cad) {
    var stages = cad.querySelectorAll('.cad__stage');
    var tabs = cad.querySelectorAll('.cad__tab');
    var cur = 0, timer = null, durations = [4600, 3400, 3400, 3800];
    function show(i) {
      cur = i;
      stages.forEach(function (s, k) {
        if (k === i && k === 0) { s.classList.remove('is-active'); void s.offsetWidth; }
        s.classList.toggle('is-active', k === i);
      });
      tabs.forEach(function (t, k) { t.classList.toggle('is-active', k === i); t.setAttribute('aria-pressed', k === i); });
    }
    function schedule() { clearTimeout(timer); timer = setTimeout(function () { show((cur + 1) % stages.length); schedule(); }, durations[cur] || 3500); }
    tabs.forEach(function (t) {
      t.addEventListener('click', function () { show(+t.dataset.go); clearTimeout(timer); timer = setTimeout(schedule, 6000); });
    });
    if (reduce) { show(1); return; }
    whenVisible(cad, schedule, function () { clearTimeout(timer); });
  });

  /* --- Janela de código: realce de sintaxe + digitação --- */
  var KW = /^(import|def|return|for|in|while|if|else|void|String|int|from|global|True|False)$/;
  function tokenize(line) {
    var out = [], re = /(#.*$|\/\/.*$)|("[^"]*"|'[^']*')|(\b\d+\b)|([A-Za-z_]\w*)(?=\s*\()|([A-Za-z_]\w*)|(\s+|.)/g, m;
    while ((m = re.exec(line))) {
      if (m[1]) out.push(['tk-c', m[1]]);
      else if (m[2]) out.push(['tk-s', m[2]]);
      else if (m[3]) out.push(['tk-n', m[3]]);
      else if (m[4]) out.push([KW.test(m[4]) ? 'tk-k' : 'tk-f', m[4]]);
      else if (m[5]) out.push([KW.test(m[5]) ? 'tk-k' : (/^(Serial|arduino|serial)$/.test(m[5]) ? 'tk-t' : ''), m[5]]);
      else out.push(['', m[6]]);
    }
    return out;
  }
  function renderStatic(code) {
    var lines = code.textContent.split('\n');
    code.innerHTML = '';
    lines.forEach(function (ln, i) {
      tokenize(ln).forEach(function (t) { var s = document.createElement('span'); if (t[0]) s.className = t[0]; s.textContent = t[1]; code.appendChild(s); });
      if (i < lines.length - 1) code.appendChild(document.createTextNode('\n'));
    });
  }

  document.querySelectorAll('[data-code]').forEach(function (box) {
    var srcs = box.querySelectorAll('.code__src');
    var tabs = box.querySelectorAll('.code__tab');
    var term = box.querySelector('[data-term]');
    var texts = Array.prototype.map.call(srcs, function (c) { return c.textContent; });
    var termLines = [['term-out', '→ G00 X10 Z0'], ['term-in', '← Ok'], ['term-out', '→ G01 X8 Z-20'], ['term-in', '← Ok'], ['term-out', '→ T0101'], ['term-in', '← ' + (term.dataset.tool || 'Ok')]];
    srcs.forEach(renderStatic);
    if (reduce) {
      term.innerHTML = termLines.map(function (l) { return '<span class="' + l[0] + '">' + l[1] + '</span>'; }).join('\n');
      return;
    }
    var running = false, visible = false, timer = null;
    var caret = document.createElement('span'); caret.className = 'caret';

    function sleep(ms) { return new Promise(function (r) { timer = setTimeout(r, ms); }); }
    async function typeCode(idx) {
      srcs.forEach(function (c, k) { c.hidden = k !== idx; });
      tabs.forEach(function (t, k) { t.classList.toggle('is-active', k === idx); });
      var code = srcs[idx], lines = texts[idx].split('\n');
      code.innerHTML = '';
      for (var i = 0; i < lines.length; i++) {
        var toks = tokenize(lines[i]);
        for (var t = 0; t < toks.length; t++) {
          var s = document.createElement('span'); if (toks[t][0]) s.className = toks[t][0];
          code.appendChild(s); code.appendChild(caret);
          var txt = toks[t][1];
          for (var ch = 0; ch < txt.length; ch++) {
            while (!visible) await sleep(300);
            s.textContent += txt[ch];
            await sleep(txt[ch] === ' ' ? 8 : 24 + Math.random() * 30);
          }
        }
        if (i < lines.length - 1) { code.insertBefore(document.createTextNode('\n'), caret); await sleep(120); }
      }
    }
    async function runTerm() {
      term.innerHTML = '';
      for (var i = 0; i < termLines.length; i++) {
        while (!visible) await sleep(300);
        var s = document.createElement('span'); s.className = termLines[i][0]; s.textContent = termLines[i][1];
        if (i) term.appendChild(document.createTextNode('\n'));
        term.appendChild(s);
        await sleep(i % 2 ? 700 : 350);
      }
    }
    async function loop() {
      running = true;
      while (true) {
        term.innerHTML = '';
        await typeCode(0); await sleep(500); await runTerm(); await sleep(1600);
        await typeCode(1); await sleep(4200);
      }
    }
    whenVisible(box, function () { visible = true; if (!running) loop(); }, function () { visible = false; });
  });

  /* --- Lightbox para imagens dos projetos --- */
  var dlg = null;
  document.addEventListener('click', function (e) {
    var btn = e.target.closest('[data-zoom]');
    if (!btn) return;
    if (!dlg) {
      dlg = document.createElement('dialog'); dlg.className = 'lightbox';
      dlg.innerHTML = '<button class="lightbox__close" type="button">×</button><img alt="">';
      dlg.querySelector('.lightbox__close').setAttribute('aria-label', document.body.dataset.close || 'Fechar');
      dlg.addEventListener('click', function (ev) { if (ev.target === dlg || ev.target.classList.contains('lightbox__close')) dlg.close(); });
      document.body.appendChild(dlg);
    }
    var img = dlg.querySelector('img');
    var src = btn.querySelector('img');
    img.src = btn.dataset.zoom; img.alt = src ? src.alt : '';
    if (dlg.showModal) dlg.showModal(); else window.open(btn.dataset.zoom, '_blank');
  });
})();
