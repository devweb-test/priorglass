(() => {
  const catalog = document.querySelector('[data-article-catalog]');
  if (!catalog) return;
  const grid = catalog.querySelector('.article-grid');
  const cards = [...catalog.querySelectorAll('[data-article-card]')];
  const normalize = value => value.toLocaleLowerCase('ru').replace(/ё/g, 'е').normalize('NFKC').replace(/[^\p{L}\p{N}]+/gu, ' ').trim();
  const items = cards.map(element => ({element, title: element.querySelector('[itemprop=headline]').textContent.trim(), search: normalize(element.querySelector('[itemprop=headline]').textContent), topics: element.dataset.topics.split(' '), date: element.dataset.date, order: Number(element.dataset.order)}));
  const topicButtons = [...catalog.querySelectorAll('[data-article-topic]')];
  const topics = new Set(topicButtons.map(button => button.dataset.articleTopic));
  const search = catalog.querySelector('#article-search');
  const year = catalog.querySelector('#article-year');
  const sort = catalog.querySelector('#article-sort');
  const count = catalog.querySelector('[data-article-count]');
  const heading = catalog.querySelector('#articles-catalog-title');
  const empty = catalog.querySelector('.article-empty');
  const more = catalog.querySelector('.article-more');
  const resetButtons = [...catalog.querySelectorAll('[data-article-reset]')];
  const reset = catalog.querySelector('.article-results [data-article-reset]');
  const step = 12;
  let state = {topic: 'all', query: '', year: 'all', sort: 'newest'};
  let limit = step;
  let timer;

  function readURL() {
    const params = new URL(location.href).searchParams;
    const requestedYear = params.get('year');
    state = {
      topic: topics.has(params.get('topic')) ? params.get('topic') : 'all',
      query: (params.get('q') || '').slice(0, 250),
      year: [...year.options].some(option => option.value === requestedYear) ? requestedYear : 'all',
      sort: ['newest', 'oldest', 'title'].includes(params.get('sort')) ? params.get('sort') : 'newest'
    };
    limit = step;
  }

  function writeURL(push = true) {
    const url = new URL(location.href);
    for (const [key, value, defaultValue] of [['topic', state.topic, 'all'], ['q', state.query, ''], ['year', state.year, 'all'], ['sort', state.sort, 'newest']]) {
      if (value === defaultValue) url.searchParams.delete(key);
      else url.searchParams.set(key, value);
    }
    url.hash = 'articles-catalog';
    if (url.href !== location.href) history[push ? 'pushState' : 'replaceState'](null, '', url);
  }

  function plural(number) {
    const tail = number % 100;
    return number % 10 === 1 && tail !== 11 ? 'статья' : [2, 3, 4].includes(number % 10) && ![12, 13, 14].includes(tail) ? 'статьи' : 'статей';
  }

  function render() {
    if (search.value !== state.query) search.value = state.query;
    year.value = state.year;
    sort.value = state.sort;
    topicButtons.forEach(button => button.setAttribute('aria-pressed', String(button.dataset.articleTopic === state.topic)));
    const tokens = normalize(state.query).split(' ').filter(Boolean);
    const filtered = items.filter(item => (state.topic === 'all' || item.topics.includes(state.topic)) && (state.year === 'all' || item.date.startsWith(state.year)) && tokens.every(token => item.search.includes(token)));
    filtered.sort(state.sort === 'title' ? (a, b) => a.title.localeCompare(b.title, 'ru') || a.order - b.order : (a, b) => (state.sort === 'oldest' ? a.date.localeCompare(b.date) : b.date.localeCompare(a.date)) || a.order - b.order);
    items.forEach(item => { item.element.hidden = true; });
    const fragment = document.createDocumentFragment();
    filtered.forEach((item, index) => { item.element.hidden = index >= limit; fragment.append(item.element); });
    grid.append(fragment);
    const shown = Math.min(limit, filtered.length);
    count.textContent = filtered.length ? `${filtered.length} ${plural(filtered.length)} · показано ${shown}` : 'Ничего не найдено';
    const active = topicButtons.find(button => button.dataset.articleTopic === state.topic);
    heading.textContent = state.topic === 'all' ? 'Все статьи' : active.firstChild.textContent.trim();
    empty.hidden = filtered.length > 0;
    more.hidden = shown >= filtered.length;
    reset.hidden = state.topic === 'all' && !state.query && state.year === 'all' && state.sort === 'newest';
  }

  function update(patch, push = true) {
    state = {...state, ...patch};
    limit = step;
    writeURL(push);
    render();
  }

  topicButtons.forEach(button => button.addEventListener('click', () => { clearTimeout(timer); update({topic: button.dataset.articleTopic, query: search.value.trim()}); }));
  document.querySelectorAll('[data-article-theme]').forEach(link => link.addEventListener('click', event => {
    if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey || event.button) return;
    event.preventDefault();
    clearTimeout(timer);
    update({topic: link.dataset.articleTheme, query: '', year: 'all'});
    catalog.scrollIntoView({behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'instant' : 'smooth', block: 'start'});
    heading.setAttribute('tabindex', '-1');
    heading.focus({preventScroll: true});
  }));
  search.addEventListener('input', () => { clearTimeout(timer); timer = setTimeout(() => update({query: search.value}, false), 180); });
  catalog.querySelector('form').addEventListener('submit', event => { event.preventDefault(); clearTimeout(timer); update({query: search.value.trim()}, false); });
  year.addEventListener('change', () => { clearTimeout(timer); update({year: year.value, query: search.value.trim()}); });
  sort.addEventListener('change', () => { clearTimeout(timer); update({sort: sort.value, query: search.value.trim()}); });
  resetButtons.forEach(button => button.addEventListener('click', () => { clearTimeout(timer); update({topic: 'all', query: '', year: 'all', sort: 'newest'}); }));
  catalog.querySelector('[data-article-more]').addEventListener('click', () => { limit += step; render(); });
  addEventListener('popstate', () => { clearTimeout(timer); readURL(); render(); });
  catalog.querySelector('.article-filter-area').hidden = false;
  readURL();
  render();
})();
