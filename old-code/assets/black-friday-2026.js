(function () {
  function initialize(host) {
  var shadow = host.shadowRoot;
  var template = host.querySelector('template[shadowrootmode]');
  if (!shadow && template) {
    shadow = host.attachShadow({ mode: 'open' });
    shadow.appendChild(template.content.cloneNode(true));
    template.remove();
  }
  var root = shadow && shadow.getElementById('bf');
  if (!root || root.dataset.bfInitialized) return;
  root.dataset.bfInitialized = 'true';
  var STORE_CART = 'https://72hours.ca/cart/add?quantity=1&id=';
  var reduceMotion = window.matchMedia ? window.matchMedia('(prefers-reduced-motion: reduce)').matches : false;

  var startAt = Date.parse(root.getAttribute('data-sale-start'));
  var endAt = Date.parse(root.getAttribute('data-sale-end'));
  var timers = Array.prototype.slice.call(root.querySelectorAll('[data-bf-timer]'));
  function pad(n) { return n < 10 ? '0' + n : String(n); }

  function tick() {
    var now = Date.now();
    var state = 'ended';
    if (now < endAt) state = now < startAt ? 'idle' : 'live';
    // The end is exclusive: Dec 1 00:00 PT includes all of Nov 30, 11:59 PM.
    var total = state === 'live' ? Math.max(0, Math.ceil((endAt - now) / 1000)) : 0;
    var parts = { d: Math.floor(total / 86400), h: Math.floor((total % 86400) / 3600), m: Math.floor((total % 3600) / 60), s: total % 60 };
    var label = root.getAttribute('data-label-' + (state === 'idle' ? 'before' : state));
    timers.forEach(function (timer) {
      var labelEl = timer.querySelector('[data-bf-timer-label]');
      if (labelEl.textContent !== label) labelEl.textContent = label;
      timer.classList.toggle('is-idle', state === 'idle');
      timer.classList.toggle('is-live', state === 'live');
      timer.classList.toggle('is-ended', state === 'ended');
      Array.prototype.forEach.call(timer.querySelectorAll('[data-bf-t]'), function (el) {
        var unit = el.getAttribute('data-bf-t');
        var value = unit === 'd' ? String(parts.d) : pad(parts[unit]);
        if (el.textContent !== value) el.textContent = value;
      });
    });
  }

  if (timers.length && !isNaN(startAt) && !isNaN(endAt)) {
    tick();
    window.setInterval(tick, 1000);
  }

  function updateCard(select) {
    var card = select.closest('[data-bf-card]');
    var opt = select.options[select.selectedIndex];
    if (!card || !opt) return;
    card.querySelector('[data-bf-price]').textContent = opt.getAttribute('data-price');
    card.querySelector('[data-bf-compare]').textContent = opt.getAttribute('data-compare');
    card.querySelector('[data-bf-save-n]').textContent = opt.getAttribute('data-save');
    card.querySelector('[data-bf-badge-n]').textContent = opt.getAttribute('data-pct');
    card.querySelector('[data-bf-add]').setAttribute('href', STORE_CART + opt.value);
    card.setAttribute('data-bf-off', opt.getAttribute('data-pct'));
    card.setAttribute('data-bf-cents', opt.getAttribute('data-cents'));
  }

  function sortGrid(mode) {
    var grid = root.querySelector('[data-bf-grid="all"]');
    if (!grid) return;
    var cards = Array.prototype.slice.call(grid.children);
    cards.sort(function (a, b) {
      if (mode === 'pct') return Number(b.getAttribute('data-bf-off')) - Number(a.getAttribute('data-bf-off'));
      if (mode === 'price') return Number(a.getAttribute('data-bf-cents')) - Number(b.getAttribute('data-bf-cents'));
      return Number(a.getAttribute('data-bf-index')) - Number(b.getAttribute('data-bf-index'));
    });
    cards.forEach(function (card) { grid.appendChild(card); });
  }

  root.addEventListener('change', function (event) {
    var target = event.target;
    if (target.matches('[data-bf-select]')) updateCard(target);
    else if (target.matches('[data-bf-sort]')) sortGrid(target.value);
  });

  root.addEventListener('click', function (event) {
    var link = event.target.closest('[data-bf-jump]');
    if (!link) return;
    var dest = shadow.getElementById(link.getAttribute('href').slice(1));
    if (!dest) return;
    event.preventDefault();
    dest.scrollIntoView({ behavior: reduceMotion ? 'auto' : 'smooth', block: 'start' });
  });
  }
  function initializeAll(scope) {
    scope.querySelectorAll('[data-bf-host]').forEach(initialize);
  }
  initializeAll(document);
  document.addEventListener('shopify:section:load', function (event) { initializeAll(event.target); });
  if (document.body.classList.contains('black-friday-site')) {
    var modalSelector = '[role="dialog"][class*="kl-private-reset"]';
    var dismissedButtons = new WeakSet();
    function releaseMarketingScrollLock() {
      // Only remove Klaviyo's lock; theme cart/menu locks remain untouched.
      if (document.body.classList.contains('klaviyo-prevent-body-scrolling')) {
        document.body.classList.remove('klaviyo-prevent-body-scrolling');
      }
    }
    function dismissMarketingModal(modal) {
      modal.inert = true;
      var close = modal.querySelector('button[aria-label="Close dialog"]');
      if (!close || dismissedButtons.has(close)) return;
      // Mark before clicking: closing the popup can itself mutate the DOM.
      dismissedButtons.add(close);
      // Wait until the popup has finished mounting its event handlers.
      window.setTimeout(function () { if (close.isConnected) close.click(); }, 250);
    }
    function inspectAddedNode(node) {
      if (node.nodeType !== 1) return;
      var modal = node.closest(modalSelector);
      if (modal) dismissMarketingModal(modal);
      node.querySelectorAll(modalSelector).forEach(dismissMarketingModal);
    }
    document.querySelectorAll(modalSelector).forEach(dismissMarketingModal);
    var observer = new MutationObserver(function (records) {
      records.forEach(function (record) {
        record.addedNodes.forEach(inspectAddedNode);
      });
    });
    observer.observe(document.body, { childList: true, subtree: true });
    // A suppressed popup may never finish closing. Release its own lock even
    // when Klaviyo applies it after insertion or leaves its fade-out mounted.
    releaseMarketingScrollLock();
    var lockObserver = new MutationObserver(releaseMarketingScrollLock);
    lockObserver.observe(document.body, { attributes: true, attributeFilter: ['class'] });
    window.addEventListener('pagehide', function () {
      observer.disconnect();
      lockObserver.disconnect();
    }, { once: true });
  }
})();
