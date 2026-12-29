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
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && topbar.classList.contains('nav-open')) { toggle.click(); toggle.focus(); }
    });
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
  var groups = ['.section h2', '.section__intro', '.destaque', '.project', '.empresa', '.skill', '.soft article', '.edu article', '.alem article'];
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

  /* Link ativo no menu */
  var links = {};
  document.querySelectorAll('.topbar nav a[href^="#"], .caso__toc a').forEach(function (a) { links[a.getAttribute('href').slice(1)] = a; });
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
    var cur = 0, timer = null, parado = false, durations = [4600, 3400, 3400, 3800];
    function show(i) {
      cur = i;
      stages.forEach(function (s, k) {
        if (k === i && k === 0) { s.classList.remove('is-active'); void s.offsetWidth; }
        s.classList.toggle('is-active', k === i);
      });
      tabs.forEach(function (t, k) { t.classList.toggle('is-active', k === i); t.setAttribute('aria-pressed', k === i); });
    }
    function schedule() { clearTimeout(timer); if (parado) return; timer = setTimeout(function () { show(cur + 1); if (cur === stages.length - 1) parado = true; else schedule(); }, durations[cur] || 3500); }
    tabs.forEach(function (t) {
      t.addEventListener('click', function () { parado = true; clearTimeout(timer); show(+t.dataset.go); });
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
    var parado = false, comecou = false, visible = false;
    var caret = document.createElement('span'); caret.className = 'caret';
    function sleep(ms) { return new Promise(function (r) { setTimeout(r, ms); }); }
    function aba(idx) {
      srcs.forEach(function (c, k) { c.hidden = k !== idx; });
      tabs.forEach(function (t, k) { t.classList.toggle('is-active', k === idx); t.setAttribute('aria-pressed', k === idx); });
    }
    function terminalPronto() {
      term.innerHTML = termLines.map(function (l) { return '<span class="' + l[0] + '">' + l[1] + '</span>'; }).join('\n');
    }
    function pronto(idx) { srcs[idx].textContent = texts[idx]; renderStatic(srcs[idx]); }
    tabs.forEach(function (t, k) {
      t.addEventListener('click', function () { parado = true; pronto(0); pronto(1); terminalPronto(); aba(k); });
    });
    if (reduce || !hasIO) { terminalPronto(); return; }

    async function digitar() {
      var code = srcs[0], lines = texts[0].split('\n');
      code.innerHTML = '';
      for (var i = 0; i < lines.length; i++) {
        var toks = tokenize(lines[i]);
        for (var t = 0; t < toks.length; t++) {
          var s = document.createElement('span'); if (toks[t][0]) s.className = toks[t][0];
          code.appendChild(s); code.appendChild(caret);
          for (var ch = 0; ch < toks[t][1].length; ch++) {
            while (!visible && !parado) await sleep(300);
            if (parado) return;
            s.textContent += toks[t][1][ch];
            await sleep(14);
          }
        }
        if (i < lines.length - 1) code.insertBefore(document.createTextNode('\n'), caret);
      }
      caret.remove();
      for (var n = 0; n < termLines.length; n++) {
        if (parado) return;
        if (n) term.appendChild(document.createTextNode('\n'));
        var l = document.createElement('span'); l.className = termLines[n][0]; l.textContent = termLines[n][1];
        term.appendChild(l);
        await sleep(400);
      }
    }
    whenVisible(box, function () { visible = true; if (!comecou) { comecou = true; digitar(); } }, function () { visible = false; });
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

/* =========================================================
   V2: selo da beta, portfólio com filtros, simulação e dicas
   ========================================================= */
(function () {
  /* O selo e o "não indexar" só existem na prévia da branch; a versão publicada nunca os mostra. */
  if (/portfolio-v2-beta/.test(location.href) || /^(localhost|127\.0\.0\.1)$/.test(location.hostname)) {
    var selo = document.createElement('p');
    selo.className = 'beta'; selo.textContent = document.body.dataset.beta || 'Beta';
    document.querySelector('.brand').insertAdjacentElement('afterend', selo);
    var robo = document.createElement('meta');
    robo.name = 'robots'; robo.content = 'noindex, nofollow';
    document.head.appendChild(robo);
  }

  /* Filtros do portfólio */
  var itens = document.querySelectorAll('.portfolio details');
  var botoes = document.querySelectorAll('[data-filtro]');
  var total = document.querySelector('.filtros__n');
  function filtrar(f) {
    var n = 0;
    itens.forEach(function (d) {
      var ok = f === 'todos' || d.dataset.cats.split(' ').indexOf(f) > -1;
      d.hidden = !ok; if (ok) n++;
    });
    botoes.forEach(function (b) { b.setAttribute('aria-pressed', b.dataset.filtro === f); });
    if (total) total.textContent = n + ' ' + (n === 1 ? total.dataset.um : total.dataset.n);
  }
  botoes.forEach(function (b) { b.addEventListener('click', function () { filtrar(b.dataset.filtro); }); });
  if (itens.length) filtrar('todos');

  /* Links para um projeto da lista abrem o item */
  function abrir() {
    var d = location.hash.indexOf('#p-') === 0 && document.getElementById(location.hash.slice(1));
    if (!d) return;
    filtrar('todos'); d.open = true; d.scrollIntoView({ block: 'center' });
  }
  window.addEventListener('hashchange', abrir);
  abrir();

  /* Simulação da automação supervisionada (dados fictícios) */
  document.querySelectorAll('[data-demo]').forEach(function (demo) {
    var botao = demo.querySelector('button'), msg = demo.querySelector('[aria-live]'), etapa = 0;
    var linhas = demo.querySelectorAll('tbody tr');
    var inicial = linhas[0].querySelector('.demo__st').textContent;
    botao.addEventListener('click', function () {
      etapa = (etapa + 1) % 3;
      linhas.forEach(function (tr) {
        var st = tr.querySelector('.demo__st'), ok = tr.dataset.r === 'ok';
        st.className = 'demo__st' + (etapa ? (ok ? ' is-ok' : ' is-erro') : '');
        st.textContent = etapa === 0 ? inicial : etapa === 1 ? (ok ? st.dataset.ok : st.dataset.erro) : (ok ? st.dataset.feito : st.dataset.fora);
      });
      msg.textContent = demo.dataset['m' + etapa];
      botao.textContent = demo.dataset['b' + etapa];
    });
  });

  /* Dica com o valor de cada semana */
  document.querySelectorAll('[data-dicas]').forEach(function (g) {
    var dica = null;
    g.addEventListener('pointermove', function (e) {
      var i = e.target.closest('[data-dica]');
      if (!i) { if (dica) dica.hidden = true; return; }
      if (!dica) { dica = document.createElement('div'); dica.className = 'dica'; dica.setAttribute('aria-hidden', 'true'); document.body.appendChild(dica); }
      dica.hidden = false; dica.textContent = i.dataset.dica;
      dica.style.left = Math.min(e.clientX + 12, window.innerWidth - dica.offsetWidth - 8) + 'px';
      dica.style.top = e.clientY - 40 + 'px';
    });
    g.addEventListener('pointerleave', function () { if (dica) dica.hidden = true; });
  });
})();
