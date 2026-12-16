(() => {
  'use strict';
  const gallery = document.querySelector('.frameless-gallery');
  if (!gallery) return;
  const buttons = [...gallery.querySelectorAll('[data-frameless-photo]')];
  const slides = [...gallery.querySelectorAll('.frameless-gallery-slide')];
  if (!buttons.length) return;
  const select = index => {
    buttons.forEach((button, i) => button.setAttribute('aria-pressed', String(i === index)));
    slides.forEach((slide, i) => { slide.hidden = i !== index; });
  };
  buttons.forEach((button, index) => button.addEventListener('click', () => select(index)));
  gallery.addEventListener('keydown', event => {
    if (!['ArrowLeft', 'ArrowRight', 'Home', 'End'].includes(event.key)) return;
    event.preventDefault();
    const active = buttons.findIndex(button => button.getAttribute('aria-pressed') === 'true');
    const index = event.key === 'Home' ? 0 : event.key === 'End' ? buttons.length - 1
      : (active + (event.key === 'ArrowRight' ? 1 : -1) + buttons.length) % buttons.length;
    select(index);
    buttons[index].focus({preventScroll: true});
  });
})();
