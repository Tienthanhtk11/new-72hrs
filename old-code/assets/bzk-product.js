(() => {
  function initialize() {
    const root = document.querySelector('.product-section[data-product-template="bzk-product-template"]');
    if (!root || root.dataset.bzkInitialized === 'true') return;
    root.dataset.bzkInitialized = 'true';

    function decorate() {
      const form = root.querySelector('bulk-pricing-form');
      const controls = form?.querySelector('.bulk-pricing-subscription-controls');
      const options = controls?.querySelector('fieldset');
      if (!form || !options) return;
      form.dataset.subscriptionDefaultOptionSet = 'true';
      if (!controls.querySelector('.bzk-subscription-copy')) {
        const copy = document.createElement('p');
        copy.className = 'bzk-subscription-copy';
        copy.textContent = 'Subscribe instead to save 5% on every order. Cancel anytime.';
        options.insertAdjacentElement('afterend', copy);
      }
      const title = form.querySelector('.bulk-pricing-table__title');
      if (title && title.textContent !== 'Buy More, Save More') {
        title.textContent = 'Buy More, Save More';
      }
      form.querySelectorAll('.bulk-pricing-table__subscribe-pct-off').forEach(badge => {
        if (badge.textContent !== '-5%') badge.textContent = '-5%';
      });
    }

    decorate();
    const observer = new MutationObserver(decorate);
    observer.observe(root, { childList: true, subtree: true });
    document.addEventListener('shopify:section:unload', event => {
      if (event.target.contains(root)) observer.disconnect();
    });
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', initialize);
  } else {
    initialize();
  }
  document.addEventListener('shopify:section:load', initialize);
})();
