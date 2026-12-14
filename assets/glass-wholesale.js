(() => {
  const select = document.getElementById('wholesale-category');
  if (!select) return;
  select.addEventListener('change', () => {
    const group = document.getElementById(select.value);
    if (!group || !group.classList.contains('wholesale-group')) return;
    group.scrollIntoView({ block: 'start', behavior: window.matchMedia('(prefers-reduced-motion: reduce)').matches ? 'instant' : 'smooth' });
    history.replaceState(null, '', '#' + group.id);
  });
})();
