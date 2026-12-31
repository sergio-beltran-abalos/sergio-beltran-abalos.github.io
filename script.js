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


// Clips play only while visible, never automatically when the visitor prefers reduced motion.
const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
for (const wrapper of document.querySelectorAll('.clip')) {
  const video = wrapper.querySelector('video');
  const toggle = wrapper.querySelector('.clip-toggle');
  let wanted = !reducedMotion;
  let visible = false;
  const update = () => {
    if (wanted && visible) video.play().catch(() => {});
    else video.pause();
    toggle.classList.toggle('paused', !wanted);
    toggle.setAttribute('aria-label', wanted ? toggle.dataset.pause : toggle.dataset.play);
  };
  toggle.hidden = false;
  toggle.addEventListener('click', () => { wanted = !wanted; update(); });
  new IntersectionObserver(([entry]) => { visible = entry.isIntersecting; update(); }, { threshold: 0.25 }).observe(wrapper);
}
