/* True Artistry site script: header state, hero photo stack, menu, reveals, inquiry form. */
(() => {
  const header = document.querySelector('.site-header');
  const hero = document.querySelector('.hero');
  const frames = hero ? [...hero.querySelectorAll('figure')] : [];
  const reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // Header turns solid once the visitor scrolls past the dark hero.
  const onScroll = () => {
    const limit = hero ? hero.offsetHeight - window.innerHeight * 0.9 : (document.querySelector('.page-hero:not(.plain)') ? 120 : -1);
    if (header && !header.classList.contains('light')) header.classList.toggle('solid', window.scrollY > limit);

    // Hero photos cross-fade as the visitor scrolls through the sticky stage.
    if (frames.length && !reduce) {
      const total = hero.offsetHeight - window.innerHeight;
      const p = Math.min(Math.max(window.scrollY / Math.max(total, 1), 0), 0.999);
      const idx = Math.floor(p * frames.length);
      frames.forEach((f, i) => f.classList.toggle('on', i === idx));
    }
  };
  window.addEventListener('scroll', onScroll, { passive: true });
  window.addEventListener('resize', onScroll);
  onScroll();

  // Mobile menu.
  const menu = document.querySelector('.mobile-menu');
  const openBtn = document.querySelector('.menu-toggle');
  const closeBtn = menu && menu.querySelector('.close');
  const setMenu = (open) => {
    if (!menu) return;
    menu.classList.toggle('open', open);
    menu.inert = !open;
    menu.setAttribute('aria-hidden', String(!open));
    openBtn && openBtn.setAttribute('aria-expanded', String(open));
    document.body.style.overflow = open ? 'hidden' : '';
    if (open) closeBtn && closeBtn.focus(); else openBtn && openBtn.focus();
  };
  openBtn && openBtn.addEventListener('click', () => setMenu(true));
  closeBtn && closeBtn.addEventListener('click', () => setMenu(false));
  document.addEventListener('keydown', (e) => { if (e.key === 'Escape' && menu && menu.classList.contains('open')) setMenu(false); });

  // Reveal on scroll.
  const targets = document.querySelectorAll('.reveal, .float-pair figure');
  if ('IntersectionObserver' in window && !reduce) {
    const io = new IntersectionObserver((entries) => {
      entries.forEach((en) => { if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); } });
    }, { rootMargin: '0px 0px -10% 0px' });
    targets.forEach((t) => io.observe(t));
  } else {
    targets.forEach((t) => t.classList.add('in'));
  }

  // Current year in the footer.
  document.querySelectorAll('[data-year]').forEach((el) => { el.textContent = new Date().getFullYear(); });

  // Preselect the event type from ?type= on the inquiry page.
  const typeSel = document.querySelector('#f-type');
  const wanted = new URLSearchParams(location.search).get('type');
  if (typeSel && wanted) {
    const opt = [...typeSel.options].find((o) => o.value.toLowerCase().startsWith(wanted.toLowerCase()));
    if (opt) typeSel.value = opt.value;
  }

  // Inquiry form: posts to FORM_ENDPOINT when set (e.g. Formspree), otherwise opens an email.
  const form = document.querySelector('#inquiry-form');
  if (form) {
    form.addEventListener('submit', async (e) => {
      e.preventDefault();
      const status = form.querySelector('.form-status');
      if (!form.reportValidity()) return;
      const data = new FormData(form);
      const endpoint = form.dataset.endpoint;
      if (endpoint) {
        status.textContent = 'Sending…';
        try {
          const res = await fetch(endpoint, { method: 'POST', body: data, headers: { Accept: 'application/json' } });
          if (!res.ok) throw new Error(String(res.status));
          form.reset();
          status.textContent = 'Thank you. We have your details and will reply with availability and a quote within 1 business day.';
        } catch (err) {
          status.textContent = 'Something went wrong. Please email info@true-artistry.com or call 407-738-1155.';
        }
        return;
      }
      const lines = [];
      data.forEach((v, k) => { if (String(v).trim()) lines.push(`${k}: ${v}`); });
      const subject = `Wedding inquiry: ${data.get('Event date') || ''}`;
      window.location.href = `mailto:info@true-artistry.com?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(lines.join('\n'))}`;
      status.textContent = 'Your email app should open with your details filled in. If it does not, email info@true-artistry.com.';
    });
  }
})();
