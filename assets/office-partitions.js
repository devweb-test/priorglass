(() => {
  const track = document.querySelector('.office-review-track');
  if (!track) return;
  const buttons = [...document.querySelectorAll('[data-office-review-dir]')];
  const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)');
  const updateButtons = () => {
    buttons[0].disabled = track.scrollLeft < 2;
    buttons[1].disabled = track.scrollLeft + track.clientWidth >= track.scrollWidth - 2;
  };
  buttons.forEach(button => {
    button.addEventListener('click', () => {
      const card = track.querySelector('.office-review-card');
      if (!card) return;
      const gap = parseFloat(getComputedStyle(track).columnGap) || 0;
      track.scrollBy({ left: Number(button.dataset.officeReviewDir) * (card.getBoundingClientRect().width + gap), behavior: reducedMotion.matches ? 'instant' : 'smooth' });
    });
  });
  track.addEventListener('keydown', event => {
    if (event.target !== track || !['ArrowLeft', 'ArrowRight'].includes(event.key)) return;
    event.preventDefault();
    buttons[event.key === 'ArrowRight' ? 1 : 0].click();
  });
  track.addEventListener('scroll', updateButtons, { passive: true });
  new ResizeObserver(updateButtons).observe(track);
  updateButtons();
})();
