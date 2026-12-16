(() => {
  const track = document.querySelector('.office-review-track');
  if (!track) return;
  const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)');
  document.querySelectorAll('[data-office-review-dir]').forEach(button => {
    button.addEventListener('click', () => {
      const card = track.querySelector('.office-review-card');
      if (!card) return;
      const gap = parseFloat(getComputedStyle(track).columnGap) || 0;
      track.scrollBy({ left: Number(button.dataset.officeReviewDir) * (card.offsetWidth + gap), behavior: reducedMotion.matches ? 'instant' : 'smooth' });
    });
  });
})();
