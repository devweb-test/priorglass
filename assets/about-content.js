(() => {
  'use strict';
  const content = document.querySelector('#page-7 .content');
  if (!content) return;
  const paths = [
    '<path d="M4 29h24M7 29V7l11-4v26m0-14 8-4v18M11 11h3m-3 6h3m-3 6h3m8-5h1m-1 5h1"/>',
    '<path d="M4 13v15h24V13M3 5h26l2 8H1ZM11 28V18h10v10M8 5l-1 8m9-8v8m8-8 1 8"/>',
    '<rect x="5" y="3" width="22" height="23" rx="5"/><path d="M5 15h22M16 3v12M8 31l4-5m12 5-4-5M10 21h2m8 0h2"/>',
    '<path d="M3 28h26M7 28V5h20v23M4 5h25M12 5v23m0-16h15M3 28v-8m-1 0h5"/><circle cx="23" cy="21" r="2"/>',
    '<path d="m5 13 3-8h16l3 8M3 23V13h26v10ZM7 23v4m18-4v4M7 17h3m12 0h3"/>',
    '<path d="m3 11 13-8 13 8ZM5 28h22M8 14v10m8-10v10m8-10v10M4 25h24"/>',
    '<rect x="3" y="5" width="26" height="24" rx="2"/><path d="M3 14h26M12 5v24m9-24v24M7 10h1m8 11h1m8 0h1"/>',
    '<path d="m16 3 12 5v8c0 8-12 13-12 13S4 24 4 16V8Z"/><path d="m10 16 4 4 8-9"/>'
  ];
  const icon = path => '<svg class="icon" viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + path + '</svg>';
  const title = text => {
    const heading = document.createElement('h2');
    heading.className = 'about-heading';
    heading.textContent = text;
    return heading;
  };
  const projects = content.querySelector('.interior-about-projects');
  const labels = ['Строительство и гостиницы', 'Торговые центры', 'Метро и железные дороги', 'Городской транспорт', 'Транспортное остекление', 'Банковский сектор', 'ТРЦ «Грозный Молл»', 'Государственные заказчики'];
  const paragraphs = [...projects.children];
  projects.before(title('Наш опыт — в ваших проектах'));
  paragraphs.forEach((paragraph, i) => {
    const card = document.createElement('article');
    card.className = 'about-sector';
    const header = document.createElement('div');
    header.className = 'about-sector-heading';
    header.innerHTML = '<span class="about-sector-icon">' + icon(paths[i]) + '</span><div class="visual-h3">' + labels[i] + '</div>';
    projects.appendChild(card);
    card.append(header, paragraph);
  });
  const story = content.querySelector('.interior-about-story');
  const storyParagraphs = [...story.children];
  const factoryPhoto = [...content.querySelectorAll(':scope>p')].find(p => p.querySelector('img'));
  const production = document.createElement('section');
  production.className = 'about-production';
  production.appendChild(title('Собственное производство стекла'));
  const overview = document.createElement('div');
  overview.className = 'about-production-intro';
  if (factoryPhoto) {
    factoryPhoto.classList.add('about-production-photo');
    overview.appendChild(factoryPhoto);
  }
  overview.appendChild(storyParagraphs[0]);
  production.appendChild(overview);
  const history = document.createElement('div');
  history.className = 'about-history-grid';
  ['Опыт с 2002 года', 'Технологии и оборудование'].forEach((label, i) => {
    const card = document.createElement('article');
    card.className = 'about-history-card';
    const heading = document.createElement('div');
    heading.className = 'visual-h3';
    heading.textContent = label;
    card.append(heading, storyParagraphs[i + 1]);
    history.appendChild(card);
  });
  production.appendChild(history);
  const quality = document.createElement('section');
  quality.className = 'about-quality';
  quality.append(title('Качество и ответственность'), storyParagraphs[3]);
  const details = document.createElement('details');
  details.className = 'about-more';
  details.innerHTML = '<summary><span class="more-closed">Читать подробнее</span><span class="more-open">Свернуть текст</span><svg class="icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg></summary>';
  storyParagraphs.slice(4).forEach(p => details.appendChild(p));
  quality.appendChild(details);
  story.append(production, quality);

  const form = document.getElementById('questions-form');
  const phone = form.elements.phone;
  phone.addEventListener('input', () => phone.setCustomValidity(''));
  // Capture before the older page's generic form listener; prepare one message.
  form.addEventListener('submit', event => {
    event.preventDefault();
    event.stopImmediatePropagation();
    const digits = phone.value.replace(/\D/g, '');
    phone.setCustomValidity(digits.length < 7 || digits.length > 15 ? 'Укажите корректный номер телефона, от 7 до 15 цифр.' : '');
    if (!form.reportValidity()) return;
    const data = new FormData(form);
    const body = ['Здравствуйте!', '', 'Вопрос о компании «Приоргласс»',
      'Имя: ' + String(data.get('name')).trim(),
      'Телефон: ' + phone.value.trim(), '',
      String(data.get('message')).trim()].join('\n');
    window.location.href = 'mailto:info@priorglass.ru?subject=' + encodeURIComponent('Вопрос о компании «Приоргласс»') + '&body=' + encodeURIComponent(body);
    const status = form.querySelector('[role=status]');
    status.textContent = 'Завершите отправку в почтовой программе. Если она не открылась, напишите на info@priorglass.ru или позвоните нам.';
    status.hidden = false;
  }, true);
})();
