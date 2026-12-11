(() => {
  'use strict';
  const tabs = [...document.querySelectorAll('.contacts-tabs [role=tab]')];
  const select = (index, save = true) => {
    tabs.forEach((tab, i) => {
      tab.setAttribute('aria-selected', String(i === index));
      tab.tabIndex = i === index ? 0 : -1;
      document.getElementById(tab.getAttribute('aria-controls')).hidden = i !== index;
    });
    if (save) {
      const url = new URL(location.href);
      url.hash = tabs[index].getAttribute('aria-controls');
      history.replaceState(null, '', url.pathname + url.search + url.hash);
    }
  };
  const readHash = () => {
    const index = tabs.findIndex(tab => tab.getAttribute('aria-controls') === location.hash.slice(1));
    if (index >= 0) select(index, false);
  };
  tabs.forEach((tab, i) => {
    tab.addEventListener('click', event => { event.stopImmediatePropagation(); select(i); }, true);
    tab.addEventListener('keydown', event => {
      let next;
      if (event.key === 'ArrowRight') next = (i + 1) % tabs.length;
      if (event.key === 'ArrowLeft') next = (i - 1 + tabs.length) % tabs.length;
      if (event.key === 'Home') next = 0;
      if (event.key === 'End') next = tabs.length - 1;
      if (next === undefined) return;
      event.preventDefault();
      event.stopImmediatePropagation();
      select(next);
      tabs[next].focus();
    }, true);
  });
  readHash();
  window.addEventListener('hashchange', readHash);
  const search = document.getElementById('contact-city-search');
  const cards = [...document.querySelectorAll('.contact-region')];
  const normalize = value => value.toLocaleLowerCase('ru').replace(/ё/g, 'е').trim();
  search.addEventListener('input', () => {
    const words = normalize(search.value).split(/\s+/).filter(Boolean);
    cards.forEach(card => { card.hidden = !words.every(word => normalize(card.textContent).includes(word)); });
    document.querySelector('.contacts-region-empty').hidden = cards.some(card => !card.hidden);
  });
  document.querySelectorAll('[data-load-map]').forEach(button => button.addEventListener('click', () => {
    const container = button.closest('[data-map-src]');
    const iframe = document.createElement('iframe');
    iframe.title = container.closest('article').querySelector('.visual-h3').textContent.trim();
    iframe.src = container.dataset.mapSrc;
    iframe.loading = 'lazy';
    iframe.referrerPolicy = 'strict-origin-when-cross-origin';
    iframe.allowFullscreen = true;
    container.replaceChildren(iframe);
  }));
})();
