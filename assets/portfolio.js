(() => {
  'use strict';
  const catalog = document.querySelector('[data-portfolio-catalog]');
  if (catalog) {
    const grid = catalog.querySelector('.portfolio-grid');
    const cards = [...grid.querySelectorAll('[data-project]')];
    const search = catalog.querySelector('#project-search');
    const sector = catalog.querySelector('#project-sector');
    const sort = catalog.querySelector('#project-sort');
    const chips = [...catalog.querySelectorAll('[data-work]')];
    const count = catalog.querySelector('[data-result-count]');
    const more = catalog.querySelector('[data-project-more]');
    const empty = catalog.querySelector('.portfolio-empty');
    const resets = [...catalog.querySelectorAll('[data-project-reset]')];
    const collator = new Intl.Collator('ru', {numeric: true, sensitivity: 'base'});
    const normalize = value => value.toLocaleLowerCase('ru').replace(/ё/g, 'е').trim();
    const step = 18;
    let activeWork = 'all';
    let limit = step;
    let timer;
    const plural = n => n % 10 === 1 && n % 100 !== 11 ? 'объект' : n % 10 >= 2 && n % 10 <= 4 && (n % 100 < 12 || n % 100 > 14) ? 'объекта' : 'объектов';
    const readState = () => {
      const params = new URLSearchParams(location.search);
      const work = params.get('work');
      activeWork = chips.some(chip => chip.dataset.work === work) ? work : 'all';
      search.value = params.get('q') || '';
      sector.value = [...sector.options].some(option => option.value === params.get('type')) ? params.get('type') : 'all';
      sort.value = ['original', 'az', 'za'].includes(params.get('sort')) ? params.get('sort') : 'original';
      limit = step;
    };
    const writeState = () => {
      const url = new URL(location.href);
      const state = {work: activeWork, q: search.value.trim(), type: sector.value, sort: sort.value};
      for (const [key, value] of Object.entries(state)) {
        if (!value || value === 'all' || value === 'original') url.searchParams.delete(key);
        else url.searchParams.set(key, value);
      }
      history.replaceState(null, '', url.pathname + url.search + url.hash);
    };
    const render = (save = true) => {
      const words = normalize(search.value).split(/\s+/).filter(Boolean);
      const results = cards.filter(card => (activeWork === 'all' || card.dataset.works.split(' ').includes(activeWork)) && (sector.value === 'all' || card.dataset.sector === sector.value) && words.every(word => normalize(card.dataset.search).includes(word)));
      results.sort((a, b) => sort.value === 'original' ? Number(a.dataset.order) - Number(b.dataset.order) : collator.compare(a.dataset.title, b.dataset.title) * (sort.value === 'za' ? -1 : 1));
      cards.forEach(card => { card.hidden = true; });
      results.forEach((card, i) => { card.hidden = i >= limit; grid.appendChild(card); });
      chips.forEach(chip => chip.setAttribute('aria-pressed', String(chip.dataset.work === activeWork)));
      count.textContent = `${results.length} ${plural(results.length)}${results.length > limit ? ` · показано ${limit}` : ''}`;
      more.parentElement.hidden = results.length <= limit;
      more.textContent = `Показать ещё ${Math.min(step, results.length - limit)} ${plural(Math.min(step, results.length - limit))}`;
      empty.hidden = results.length !== 0;
      resets.forEach(button => { button.hidden = activeWork === 'all' && sector.value === 'all' && !search.value && sort.value === 'original'; });
      if (save) writeState();
    };
    const update = () => { limit = step; render(); };
    chips.forEach(chip => chip.addEventListener('click', () => { activeWork = chip.dataset.work; update(); }));
    search.addEventListener('input', () => { clearTimeout(timer); timer = setTimeout(update, 160); });
    sector.addEventListener('change', update);
    sort.addEventListener('change', update);
    more.addEventListener('click', () => {
      const previouslyVisible = grid.querySelectorAll('[data-project]:not([hidden])').length;
      limit += step; render();
      const next = grid.querySelectorAll('[data-project]:not([hidden])')[previouslyVisible]?.querySelector('a');
      next?.focus({preventScroll: true});
    });
    resets.forEach(button => button.addEventListener('click', () => { clearTimeout(timer); search.value = ''; sector.value = 'all'; sort.value = 'original'; activeWork = 'all'; update(); }));
    window.addEventListener('popstate', () => { readState(); render(false); });
    readState(); render(false);
    catalog.querySelector('.portfolio-filter-area').hidden = false;
    catalog.querySelector('.portfolio-result-bar').hidden = false;
  }

  const gallery = document.querySelector('[data-project-gallery]');
  if (gallery) {
    const photos = [...gallery.querySelectorAll('.project-photo')];
    const thumbnails = [...gallery.querySelectorAll('[data-photo-index]')];
    const prev = gallery.querySelector('[data-photo-prev]');
    const next = gallery.querySelector('[data-photo-next]');
    const thumbTrack = gallery.querySelector('.project-thumbnails');
    const reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;
    let index = 0;
    const show = value => {
      index = Math.max(0, Math.min(photos.length - 1, value));
      photos.forEach((photo, i) => {
        photo.hidden = i !== index;
        if (i === index) photo.querySelector('img').loading = 'eager';
      });
      thumbnails.forEach((button, i) => button.setAttribute('aria-current', String(i === index)));
      prev.disabled = index === 0;
      next.disabled = index === photos.length - 1;
      const thumb = thumbnails[index];
      if (thumb) thumbTrack.scrollTo({left: thumb.offsetLeft - thumbTrack.offsetLeft - (thumbTrack.clientWidth - thumb.clientWidth) / 2, behavior: reduced ? 'instant' : 'smooth'});
    };
    thumbnails.forEach(button => button.addEventListener('click', () => show(Number(button.dataset.photoIndex))));
    prev.addEventListener('click', () => show(index - 1));
    next.addEventListener('click', () => show(index + 1));
    gallery.addEventListener('keydown', event => {
      if (event.altKey || event.ctrlKey || event.metaKey || event.shiftKey) return;
      const keys = {ArrowLeft: index - 1, ArrowRight: index + 1, Home: 0, End: photos.length - 1};
      if (!(event.key in keys)) return;
      event.preventDefault();
      show(keys[event.key]);
      if (event.target.matches('[data-photo-index]')) thumbnails[index].focus({preventScroll: true});
    });
    let start;
    let swiped = false;
    const stage = gallery.querySelector('.project-photo-track');
    stage.addEventListener('pointerdown', event => { swiped = false; if (event.pointerType === 'touch') start = {x: event.clientX, y: event.clientY}; });
    stage.addEventListener('pointerup', event => {
      if (!start) return;
      const dx = event.clientX - start.x, dy = event.clientY - start.y;
      start = null;
      if (Math.abs(dx) > 55 && Math.abs(dx) > Math.abs(dy) * 1.5) { swiped = true; show(index + (dx < 0 ? 1 : -1)); }
    });
    stage.addEventListener('click', event => { if (swiped) { event.preventDefault(); event.stopImmediatePropagation(); swiped = false; } }, true);
    stage.addEventListener('pointercancel', () => { start = null; });
    thumbTrack.hidden = photos.length < 2;
    gallery.querySelector('.project-gallery-footer').hidden = photos.length < 2;
    show(0);
  }
})();
