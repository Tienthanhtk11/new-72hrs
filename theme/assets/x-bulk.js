// Marks the bulk price row that matches the chosen quantity. "quantity:change" does not bubble, so listen in the capture phase.
document.addEventListener('quantity:change', (e) => {
  const rows = [...(e.target.closest('.shopify-section, tool-tip')?.querySelectorAll('[data-x-bulk] tbody tr') ?? [])];
  const active = rows.filter((r) => Number(r.dataset.qty) <= Number(e.detail.qty)).pop();
  rows.forEach((r) => r.classList.toggle('is-active', r === active));
}, true);
