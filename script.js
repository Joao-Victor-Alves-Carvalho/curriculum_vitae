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
    '.media-slot', '.side', '.skill', '.soft article', '.timeline li', '.edu article', '.subhead', '.volunteer', '.contact__inner > *'];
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
