(() => {
  function initialize(root) {
    if (root.dataset.initialized === 'true') return;
    root.dataset.initialized = 'true';

  const RATE = 0.10;
  const CODE = 'HALLOWEEN10';
  const ITEMS = {
    fak: { name: 'First Aid Kit', price: 24.99, list: 29.99, variant: '39645592977504' },
    ltr: { name: 'Electric Lighter', price: 15.99, list: 19.99, variant: '39641050120288' }
  };
  const money = n => '$' + n.toFixed(2);
  const r2 = n => Math.round(n * 100) / 100;

  const $ = id => root.querySelector('#hbpage-' + id);
  const picks = { fak: $('pickFak'), ltr: $('pickLtr') };
  const qtys = { fak: $('qtyFak'), ltr: $('qtyLtr') };
  const els = {
    label: $('mathLabel'), sub: $('mathSub'), off: $('mathOff'), total: $('mathTotal'), save: $('mathSave'),
    btn: $('addBundle'), btnLabel: $('btnLabel'), btnTotal: $('btnTotal'),
    sticky: $('stickyBtn'), stickyTotal: $('stickyTotal'), stickyMeta: $('stickyMeta')
  };

  function cartUrl(lines) {

    return 'https://72hours.ca/cart/' + lines.map(l => l.variant + ':' + l.qty).join(',') + '?discount=' + CODE;
  }

  function selection() {
    const out = [];
    for (const key of Object.keys(ITEMS)) {
      if (!picks[key] || !picks[key].checked) continue;
      const q = Math.min(10, Math.max(1, parseInt(qtys[key].value, 10) || 1));
      qtys[key].value = q;
      out.push({ key, qty: q, ...ITEMS[key] });
    }
    return out;
  }

  function render() {
    if (!els.sub) return;
    const sel = selection();
    Object.keys(picks).forEach(k => {
      const row = picks[k] && picks[k].closest('.hbpage-hb-pick');
      if (row) row.classList.toggle('hbpage-is-on', picks[k].checked);
    });

    let sub = 0, off = 0, list = 0, units = 0;
    sel.forEach(l => { sub += l.price * l.qty; off += r2(l.price * l.qty * RATE); list += l.list * l.qty; units += l.qty; });
    sub = r2(sub); off = r2(off);
    const total = r2(sub - off);

    if (!sel.length) {
      els.label.textContent = 'No items selected';
      els.sub.textContent = '$0.00';
      els.off.textContent = '− $0.00';
      els.total.innerHTML = '$0.00<small>CAD</small>';
      els.save.textContent = 'Tick an item above to see your price';
      els.btnLabel.textContent = 'Select an item';
      els.btnTotal.textContent = '';
      els.btn.classList.add('hbpage-is-disabled');
      els.btn.setAttribute('aria-disabled', 'true');
      els.btn.removeAttribute('href');
      if (els.sticky) { els.stickyTotal.textContent = '$0.00'; els.stickyMeta.textContent = 'Select an item above'; els.sticky.textContent = 'Select an item'; els.sticky.setAttribute('aria-disabled', 'true'); els.sticky.classList.add('hbpage-is-disabled'); els.sticky.removeAttribute('href'); }
      return;
    }

    els.label.textContent = units + (units === 1 ? ' item' : ' items') + ' at current ' + (units === 1 ? 'price' : 'prices');
    els.sub.textContent = money(sub);
    els.off.textContent = '− ' + money(off);
    els.total.innerHTML = money(total) + '<small>CAD</small>';
    els.save.textContent = 'You save ' + money(off) + ' · 10% off ' + (sel.length === 1 ? 'this item' : 'each item');

    const url = cartUrl(sel);
    let label, stickyLabel, meta;
    if (sel.length === 2) { label = 'Add both to cart'; stickyLabel = 'Add both to cart'; meta = 'Kit + lighter'; }
    else { label = 'Add the ' + sel[0].name.toLowerCase() + ' to cart'; stickyLabel = 'Add ' + sel[0].name.toLowerCase(); meta = sel[0].name; }
    if (units > sel.length) meta += ' · ' + units + ' units';

    els.btnLabel.textContent = label;
    els.btnTotal.textContent = ' — ' + money(total);
    els.btn.classList.remove('hbpage-is-disabled');
    els.btn.removeAttribute('aria-disabled');
    els.btn.href = url;
    if (els.sticky) {
      els.stickyTotal.textContent = money(total);
      els.stickyMeta.textContent = meta + ' · ends Oct 31';
      els.sticky.textContent = stickyLabel;
      els.sticky.removeAttribute('aria-disabled'); els.sticky.classList.remove('hbpage-is-disabled');
      els.sticky.href = url;
    }
  }

  Object.values(picks).forEach(cb => cb && cb.addEventListener('change', render));
  Object.values(qtys).forEach(inp => inp && inp.addEventListener('input', render));
  root.querySelectorAll('.hbpage-qty--sm button[data-for]').forEach(b => {
    b.addEventListener('click', () => {
      const inp = $(b.dataset.for.replace(/^hbpage-/, ''));
      if (!inp) return;
      if (b.dataset.step === '1') inp.stepUp(); else inp.stepDown();
      render();
    });
  });
  render();

  const END = new Date('2026-10-31T23:59:59-07:00').getTime();
  const pad = n => String(n).padStart(2, '0');
  const timers = [{ d: $('tD'), h: $('tH'), m: $('tM'), s: $('tS') }];
  root.querySelectorAll('[data-timer]').forEach(t => timers.push({
    d: t.querySelector('[data-d]'), h: t.querySelector('[data-h]'), m: t.querySelector('[data-m]'), s: t.querySelector('[data-s]')
  }));
  function tick() {
    let diff = Math.max(0, END - Date.now());
    const d = Math.floor(diff / 864e5); diff -= d * 864e5;
    const h = Math.floor(diff / 36e5); diff -= h * 36e5;
    const m = Math.floor(diff / 6e4); diff -= m * 6e4;
    const s = Math.floor(diff / 1e3);
    timers.forEach(t => { if (!t.d) return; t.d.textContent = d; t.h.textContent = pad(h); t.m.textContent = pad(m); t.s.textContent = pad(s); });
  }
  tick();
  const countdown = setInterval(tick, 1000);

  root.querySelectorAll('.hbpage-hb-prod').forEach(card => {
    const main = card.querySelector('.hbpage-hb-prod__main');
    const thumbs = [...card.querySelectorAll('.hbpage-hb-prod__thumbs button')];
    thumbs.forEach(b => b.addEventListener('click', () => {
      thumbs.forEach(x => x.classList.toggle('hbpage-is-on', x === b));
      main.src = b.dataset.src;
      main.alt = b.getAttribute('aria-label');
    }));
  });

  const sticky = $('stickyBuy');
  const buyBox = root.querySelector('.hbpage-hb-buy');
  let stickyObserver;
  if (sticky && buyBox && 'IntersectionObserver' in window) {
    stickyObserver = new IntersectionObserver(([entry]) => {
      sticky.classList.toggle('hbpage-is-visible', !entry.isIntersecting && entry.boundingClientRect.top < 0);
    }, { threshold: 0 });
    stickyObserver.observe(buyBox);
  }
  let io;
  if ('IntersectionObserver' in window) {
    io = new IntersectionObserver(entries => {
      entries.forEach(e => { if (e.isIntersecting) { e.target.classList.add('hbpage-is-in'); io.unobserve(e.target); } });
    }, { threshold: 0.1, rootMargin: '0px 0px -5% 0px' });
    root.querySelectorAll('.hbpage-steps__grid li, .hbpage-hb-prod, .hbpage-fcard, .hbpage-rq__card, .hbpage-hb-how__steps li, .hbpage-hb-stat, .hbpage-hb-way').forEach(el => {
      el.classList.add('hbpage-reveal'); io.observe(el);
    });
  }


    root.cleanupHalloweenBundle = () => {
      clearInterval(countdown);
      stickyObserver?.disconnect();
      io?.disconnect();
    };
  }
  document.querySelectorAll('[data-halloween-bundle]').forEach(initialize);
  document.addEventListener('shopify:section:load', event => {
    event.target.querySelectorAll('[data-halloween-bundle]').forEach(initialize);
  });
  document.addEventListener('shopify:section:unload', event => {
    event.target.querySelectorAll('[data-halloween-bundle]').forEach(root => root.cleanupHalloweenBundle?.());
  });
})();
