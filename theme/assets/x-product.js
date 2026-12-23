class XProduct extends HTMLElement {
  connectedCallback() {
    this.variants = JSON.parse(this.querySelector('[data-variants]').textContent);
    this.money = new Intl.NumberFormat(document.documentElement.lang, { style: 'currency', currency: this.dataset.currency, currencyDisplay: 'narrowSymbol' });
    this.addEventListener('change', (e) => {
      if (e.target.dataset.url) { location.href = e.target.dataset.url; return; }
      if (e.target.matches('[data-position]')) this.pickVariant();
    });
    this.addEventListener('input', (e) => { if (e.target.name === 'quantity') this.markTier(); });
    this.markTier();
  }

  pickVariant() {
    const chosen = [...this.querySelectorAll('[data-position]:checked')]
      .sort((a, b) => a.dataset.position - b.dataset.position).map((i) => i.value);
    const v = this.variants.find((x) => x.options.every((o, i) => o === chosen[i]));
    const button = this.querySelector('[data-add]');
    if (button) {
      button.disabled = !v?.available;
      button.textContent = !v ? this.dataset.unavailable : v.available ? this.dataset.add : this.dataset.soldOut;
    }
    if (!v) return;
    const id = this.querySelector('form [name="id"]');
    if (id) id.value = v.id;
    const price = this.querySelector('[data-price]');
    if (price) {
      price.textContent = this.money.format(v.price / 100);
      if (v.compare_at_price > v.price) {
        const s = document.createElement('s');
        s.textContent = this.money.format(v.compare_at_price / 100);
        price.append(' ', s);
      }
    }
    const hero = this.querySelector('[data-hero]');
    if (hero && v.featured_image) {
      hero.removeAttribute('srcset');
      hero.src = `${v.featured_image.src}${v.featured_image.src.includes('?') ? '&' : '?'}width=1200`;
      hero.alt = v.featured_image.alt || v.name;
    }
    const url = new URL(location.href);
    url.searchParams.set('variant', v.id);
    history.replaceState({}, '', url);
  }

  markTier() {
    const rows = [...this.querySelectorAll('[data-x-bulk] tbody tr')];
    const qty = Number(this.querySelector('[name="quantity"]')?.value) || 1;
    const active = rows.filter((r) => Number(r.dataset.qty) <= qty).pop();
    rows.forEach((r) => r.classList.toggle('is-active', r === active));
  }
}
customElements.define('x-product', XProduct);

document.addEventListener('change', (e) => {
  const form = e.target.closest('[data-x-autosubmit]');
  if (form) form.requestSubmit();
});
document.addEventListener('submit', (e) => {
  // Keep empty price fields out of the URL.
  if (e.target.matches('[data-x-autosubmit]')) e.target.querySelectorAll('input[type="number"]').forEach((i) => { if (!i.value) i.disabled = true; });
});
