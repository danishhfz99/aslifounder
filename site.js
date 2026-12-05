{
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const wide = () => innerWidth > 768;
  const store = { get(k) { try { return sessionStorage.getItem(k); } catch (e) { return null; } }, set(k, v) { try { sessionStorage.setItem(k, v); } catch (e) {} } };

  /* split headline words */
  document.querySelectorAll('[data-split]').forEach((el) => {
    let i = 0;
    const walk = (node) => {
      [...node.childNodes].forEach((n) => {
        if (n.nodeType === 3) {
          const frag = document.createDocumentFragment();
          n.textContent.split(/(\s+)/).forEach((part) => {
            if (!part) return;
            if (/^\s+$/.test(part)) { frag.append(' '); return; }
            const w = document.createElement('span'); w.className = 'w';
            const s = document.createElement('span'); s.textContent = part; s.style.setProperty('--i', i++);
            w.append(s); frag.append(w);
          });
          n.replaceWith(frag);
        } else if (n.nodeType === 1 && n.tagName !== 'BR' && n.tagName !== 'svg') walk(n);
      });
    };
    walk(el);
  });

  /* page wipe between pages */
  const wipe = document.querySelector('.wipe');
  const ready = () => requestAnimationFrame(() => document.body.classList.add('is-ready'));
  if (wipe && !reduce && store.get('af-wipe') === '1') {
    store.set('af-wipe', '0');
    wipe.classList.add('is-cover');
    wipe.style.transition = 'none';
    requestAnimationFrame(() => requestAnimationFrame(() => {
      wipe.style.transition = '';
      wipe.classList.remove('is-cover'); wipe.classList.add('is-leaving');
      setTimeout(ready, 250);
      setTimeout(() => wipe.classList.remove('is-leaving'), 700);
    }));
  } else ready();
  document.querySelectorAll('a[href$=".html"], a[href*=".html#"]').forEach((a) => {
    a.addEventListener('click', (e) => {
      if (reduce || !wipe || e.metaKey || e.ctrlKey || e.shiftKey || a.target === '_blank') return;
      e.preventDefault();
      store.set('af-wipe', '1');
      wipe.classList.remove('is-leaving'); wipe.classList.add('is-cover');
      setTimeout(() => { location.href = a.getAttribute('href'); }, 520);
      setTimeout(clearWipe, 2500); /* safety: never leave the cover up */
    });
  });
  /* back/forward: phones restore the page from memory with the cover still up, so clear it */
  function clearWipe() {
    if (!wipe) return;
    wipe.style.transition = 'none';
    wipe.classList.remove('is-cover', 'is-leaving');
    store.set('af-wipe', '0');
    document.body.classList.add('is-ready');
    requestAnimationFrame(() => { wipe.style.transition = ''; });
  }
  addEventListener('pageshow', (e) => { if (e.persisted) clearWipe(); });

  /* phone menu */
  const menu = document.querySelector('.menu');
  const openBtn = document.querySelector('.burger');
  if (menu && openBtn) {
    const closeBtn = menu.querySelector('.burger');
    const setOpen = (on) => {
      menu.classList.toggle('is-open', on);
      openBtn.setAttribute('aria-expanded', on);
      document.documentElement.style.overflow = on ? 'hidden' : '';
      (on ? closeBtn : openBtn).focus();
    };
    openBtn.addEventListener('click', () => setOpen(true));
    closeBtn.addEventListener('click', () => setOpen(false));
    addEventListener('keydown', (e) => { if (e.key === 'Escape' && menu.classList.contains('is-open')) setOpen(false); });
  }

  /* reveals */
  const io = new IntersectionObserver((es) => es.forEach((e) => { if (e.isIntersecting) { e.target.classList.add('is-in'); io.unobserve(e.target); } }), { rootMargin: '0px 0px -12% 0px' });
  document.querySelectorAll('[data-reveal], .tries, .flow').forEach((el) => io.observe(el));

  /* story: the sticky year follows the role in view */
  const yr = document.querySelector('.career__year b span');
  if (yr) {
    const cards = [...document.querySelectorAll('[data-year]')];
    let tick = false;
    const pick = () => {
      tick = false;
      const mid = innerHeight * 0.45;
      let best = cards[0], d = Infinity;
      cards.forEach((c) => { const r = c.getBoundingClientRect(); const dist = r.top <= mid && r.bottom >= mid ? 0 : Math.min(Math.abs(r.top - mid), Math.abs(r.bottom - mid)); if (dist < d) { d = dist; best = c; } });
      const y = best.dataset.year; if (yr.textContent === y) return;
      const nm = document.querySelector('.career__name'); if (nm && best.dataset.name) nm.textContent = best.dataset.name;
      yr.textContent = y; yr.classList.remove('roll'); void yr.offsetWidth; if (!reduce) yr.classList.add('roll');
    };
    addEventListener('scroll', () => { if (!tick) { tick = true; requestAnimationFrame(pick); } }, { passive: true });
    pick();
  }

  /* counters */
  const fmt = (n) => Math.round(n).toLocaleString('en-IN');
  const countIO = new IntersectionObserver((es) => es.forEach((e) => {
    if (!e.isIntersecting) return;
    countIO.unobserve(e.target);
    const el = e.target, to = +el.dataset.count, pre = el.dataset.pre || '', suf = el.dataset.suf || '';
    if (reduce) { el.textContent = pre + fmt(to) + suf; return; }
    const t0 = performance.now(), dur = 1400;
    const step = (now) => { const k = Math.min(1, (now - t0) / dur); el.textContent = pre + fmt(to * (1 - Math.pow(1 - k, 4))) + suf; if (k < 1) requestAnimationFrame(step); };
    requestAnimationFrame(step);
  }), { threshold: 0.4 });
  document.querySelectorAll('[data-count]').forEach((el) => countIO.observe(el));

  /* magnetic buttons */
  if (!reduce && matchMedia('(pointer: fine)').matches) {
    document.querySelectorAll('.btn').forEach((b) => {
      b.addEventListener('pointermove', (e) => { const r = b.getBoundingClientRect(); b.style.translate = ((e.clientX - r.left - r.width / 2) * 0.18).toFixed(1) + 'px ' + ((e.clientY - r.top - r.height / 2) * 0.28).toFixed(1) + 'px'; });
      b.addEventListener('pointerleave', () => { b.style.translate = ''; });
    });
  }

  /* video player */
  const player = document.querySelector('.player');
  if (player) {
    const pv = player.querySelector('video');
    document.querySelectorAll('[data-play]').forEach((b) => b.addEventListener('click', (e) => {
      const w = Math.min(innerWidth * 0.92, 440), h = Math.min(w * 16 / 9, innerHeight * 0.92);
      const left = (innerWidth - w) / 2, top = (innerHeight - h) / 2;
      const x = e.clientX || innerWidth / 2, y = e.clientY || innerHeight / 2;
      player.style.setProperty('--ox', (x - left) + 'px'); player.style.setProperty('--oy', (y - top) + 'px');
      pv.src = b.dataset.play; pv.poster = b.dataset.poster || '';
      player.querySelector('.visually-hidden').textContent = b.dataset.title || 'Video';
      player.showModal();
      pv.play().catch(() => {});
    }));
    const close = () => { pv.pause(); pv.removeAttribute('src'); pv.load(); player.close(); };
    player.querySelector('.player__close').addEventListener('click', close);
    player.addEventListener('click', (e) => { if (e.target === player) close(); });
    player.addEventListener('cancel', () => { pv.pause(); });
  }

  /* looping hero reel with pause */
  document.querySelectorAll('[data-loop]').forEach((box) => {
    const v = box.querySelector('video'), btn = box.querySelector('[data-loop-toggle]');
    if (!v) return;
    const s = { seen: false, held: reduce };
    const sync = () => { const run = s.seen && !s.held; box.classList.toggle('is-running', run); run ? v.play().catch(() => {}) : v.pause(); if (btn) btn.textContent = run ? 'Pause preview' : 'Play preview'; };
    if (btn) btn.addEventListener('click', () => { s.held = !s.held; sync(); });
    new IntersectionObserver(([e]) => { s.seen = e.isIntersecting; sync(); }).observe(box);
  });

  /* door hover videos */
  document.querySelectorAll('.door video').forEach((v) => {
    const d = v.closest('.door');
    const on = () => { if (!reduce) { v.preload = 'auto'; v.play().catch(() => {}); } };
    const off = () => v.pause();
    d.addEventListener('pointerenter', (e) => { if (e.pointerType === 'mouse') on(); }); d.addEventListener('pointerleave', off);
    addEventListener('pagehide', off);
    d.addEventListener('focus', on); d.addEventListener('blur', off);
  });

  /* reel rail buttons */
  document.querySelectorAll('[data-rail]').forEach((wrap) => {
    const rail = wrap.querySelector('.rail');
    wrap.querySelectorAll('[data-dir]').forEach((b) => b.addEventListener('click', () => rail.scrollBy({ left: +b.dataset.dir * rail.clientWidth * 0.6, behavior: reduce ? 'auto' : 'smooth' })));
  });

  /* tour: steps switch the screenshot */
  const steps = [...document.querySelectorAll('.tour__step')];
  if (steps.length) {
    const imgs = [...document.querySelectorAll('.tour__frame img')];
    const tio = new IntersectionObserver((es) => es.forEach((e) => {
      if (!e.isIntersecting) return;
      const k = steps.indexOf(e.target);
      steps.forEach((s, i) => s.classList.toggle('is-on', i === k));
      imgs.forEach((im, i) => im.classList.toggle('is-on', i === k));
    }), { rootMargin: '-45% 0px -45% 0px' });
    steps.forEach((s) => tio.observe(s));
    steps[0].classList.add('is-on'); imgs[0] && imgs[0].classList.add('is-on');
  }

  /* topic drawer */
  const drawer = document.querySelector('.drawer');
  const topicData = document.getElementById('topic-data');
  if (drawer && topicData) {
    const data = JSON.parse(topicData.textContent);
    const tick = '<svg viewBox="0 0 40 40" aria-hidden="true"><path d="M5 21 l10 11 l20 -26" fill="none" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/></svg>';
    let last = null;
    document.querySelectorAll('[data-topic]').forEach((b) => b.addEventListener('click', () => {
      const t = data[+b.dataset.topic]; last = b;
      drawer.querySelector('.drawer__n').textContent = 'Topic ' + String(+b.dataset.topic + 1).padStart(2, '0');
      drawer.querySelector('h2').textContent = t.title;
      const ul = drawer.querySelector('ul'); ul.innerHTML = '';
      t.points.forEach((p) => { const li = document.createElement('li'); li.innerHTML = tick; const sp = document.createElement('span'); sp.textContent = p; li.append(sp); ul.append(li); });
      drawer.showModal();
    }));
    drawer.querySelector('.drawer__close').addEventListener('click', () => drawer.close());
    drawer.addEventListener('click', (e) => { if (e.target === drawer) drawer.close(); });
    drawer.addEventListener('close', () => last && last.focus());
  }

  /* the ₹500 slip */
  const slip = document.getElementById('slip');
  if (slip) {
    const BASE = 200, costs = [...slip.querySelectorAll('.cost')], keepEl = slip.querySelector('#keep'), note = slip.querySelector('#note'), all = slip.querySelector('#countAll');
    let shown = BASE, raf = 0, timers = [];
    const target = () => BASE - costs.reduce((s, b) => s + (b.getAttribute('aria-pressed') === 'true' ? +b.dataset.amt : 0), 0);
    const paint = () => {
      const t = target(), on = costs.filter((b) => b.getAttribute('aria-pressed') === 'true').length;
      cancelAnimationFrame(raf);
      const from = shown, t0 = performance.now(), dur = reduce ? 0 : 420;
      const step = (now) => { const k = dur ? Math.min(1, (now - t0) / dur) : 1; shown = from + (t - from) * (1 - Math.pow(1 - k, 3)); keepEl.textContent = '₹' + fmt(shown); if (k < 1) raf = requestAnimationFrame(step); };
      raf = requestAnimationFrame(step);
      keepEl.classList.toggle('is-low', t <= 50);
      note.textContent = on === 0 ? 'Tap a cost to add it.' : on === costs.length ? '₹5 on a ₹500 sale. That is 1%.' : (costs.length - on) + ' more cost' + (costs.length - on === 1 ? '' : 's') + ' still hiding.';
      all.disabled = on === costs.length;
    };
    costs.forEach((b) => b.addEventListener('click', () => { b.setAttribute('aria-pressed', b.getAttribute('aria-pressed') === 'true' ? 'false' : 'true'); paint(); }));
    all.addEventListener('click', () => { timers.forEach(clearTimeout); timers = []; costs.filter((b) => b.getAttribute('aria-pressed') !== 'true').forEach((b, i) => timers.push(setTimeout(() => { b.setAttribute('aria-pressed', 'true'); paint(); }, reduce ? 0 : i * 320))); });
    slip.querySelector('#reset').addEventListener('click', () => { timers.forEach(clearTimeout); timers = []; costs.forEach((b) => b.setAttribute('aria-pressed', 'false')); paint(); });
  }

  /* GSAP: marquee, pinned sideways scroll, product tilt */
  const g = window.gsap, ST = window.ScrollTrigger;
  const mq = document.querySelector('.marquee');
  if (mq) {
    const track = mq.querySelector('.marquee__track'), btn = mq.querySelector('.marquee__toggle');
    let held = reduce, seen = false, tween = null;
    if (g && !reduce) tween = g.to(track, { xPercent: -50, duration: 28, ease: 'none', repeat: -1, paused: true });
    const sync = () => { if (!tween) return; (seen && !held) ? tween.play() : tween.pause(); if (btn) btn.textContent = held ? 'Play' : 'Pause'; };
    if (btn) btn.addEventListener('click', () => { held = !held; sync(); });
    mq.addEventListener('pointerenter', () => tween && tween.pause());
    mq.addEventListener('pointerleave', sync);
    new IntersectionObserver(([e]) => { seen = e.isIntersecting; sync(); }).observe(mq);
    if (tween && ST) ST.create({ onUpdate: (self) => { if (!seen || held) return; const v = Math.min(4, 1 + Math.abs(self.getVelocity()) / 600); g.to(tween, { timeScale: self.direction < 0 ? -v : v, duration: 0.2, overwrite: true }); g.to(tween, { timeScale: self.direction < 0 ? -1 : 1, duration: 1.2, delay: 0.25 }); } });
  }
  if (g && ST && !reduce) {
    g.registerPlugin(ST);
    const mm = g.matchMedia();
    mm.add('(min-width: 769px)', () => {
      document.querySelectorAll('[data-hpin]').forEach((pin) => {
        const track = pin.firstElementChild, bar = pin.parentElement.querySelector('.progress i');
        const dist = () => Math.max(0, track.scrollWidth - pin.clientWidth);
        g.to(track, { x: () => -dist(), ease: 'none', scrollTrigger: { trigger: pin, start: 'center center', end: () => '+=' + dist(), pin: true, scrub: 0.6, invalidateOnRefresh: true, onUpdate: (s) => { if (bar) bar.style.transform = 'scaleX(' + s.progress + ')'; } } });
      });
    });
    document.querySelectorAll('[data-tilt]').forEach((el) => {
      g.fromTo(el, { rotateX: 22, scale: 0.9, y: 40 }, { rotateX: 0, scale: 1, y: 0, ease: 'none', scrollTrigger: { trigger: el, start: 'top 95%', end: 'top 25%', scrub: 0.5 } });
    });
    addEventListener('load', () => ST.refresh());
  }
}
