// The full project list is visible when JavaScript is disabled.
const filters = document.querySelectorAll('[data-filter]');
const projects = Array.from(document.querySelectorAll('[data-category]'));
const status = document.querySelector('#filter-status');

for (const filter of filters) {
  filter.addEventListener('click', () => {
    const selected = filter.dataset.filter;
    for (const button of filters) {
      const isSelected = button === filter;
      button.classList.toggle('active', isSelected);
      button.setAttribute('aria-pressed', String(isSelected));
    }
    let visibleCount = 0;
    for (const project of projects) {
      const matches = selected === 'all' || project.dataset.category.split(' ').includes(selected);
      project.hidden = !matches;
      if (matches) visibleCount += 1;
    }
    status.textContent = document.documentElement.lang === 'es'
      ? `${visibleCount} proyectos visibles`
      : `${visibleCount} projects visible`;
  });
}
