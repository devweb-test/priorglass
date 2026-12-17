(() => {
  'use strict';
  document.querySelectorAll('[data-material-slider]').forEach(gallery => {
    const track = gallery.querySelector('.glass-material-track');
    const previous = gallery.querySelector('[data-material-dir="-1"]');
    const next = gallery.querySelector('[data-material-dir="1"]');
    if (!track || !previous || !next) return;
    const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)');
    const update = () => {
      previous.disabled = track.scrollLeft <= 2;
      next.disabled = track.scrollLeft + track.clientWidth >= track.scrollWidth - 2;
    };
    const move = direction => {
      const photo = track.querySelector('.glass-material-photo');
      if (!photo) return;
      const gap = parseFloat(getComputedStyle(track).columnGap) || 0;
      track.scrollBy({
        left: direction * (photo.getBoundingClientRect().width + gap),
        behavior: reducedMotion.matches ? 'auto' : 'smooth'
      });
    };
    previous.addEventListener('click', () => move(-1));
    next.addEventListener('click', () => move(1));
    track.addEventListener('scroll', update, {passive: true});
    track.addEventListener('keydown', event => {
      if (event.altKey || event.ctrlKey || event.metaKey || event.shiftKey) return;
      if (event.key === 'ArrowLeft' || event.key === 'ArrowRight') {
        event.preventDefault();
        move(event.key === 'ArrowLeft' ? -1 : 1);
      } else if (event.key === 'Home' || event.key === 'End') {
        event.preventDefault();
        track.scrollTo({left: event.key === 'Home' ? 0 : track.scrollWidth,
          behavior: reducedMotion.matches ? 'auto' : 'smooth'});
      }
    });
    if ('ResizeObserver' in window) new ResizeObserver(update).observe(track);
    else window.addEventListener('resize', update);
    update();
  });
})();
