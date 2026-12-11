(() => {
  'use strict';
  const form = document.getElementById('tempered-glass-calculator');
  const fields = form.elements;
  const status = form.querySelector('.calculator__status');
  const number = name => Number(fields[name].value);
  const setText = (id, value) => { document.getElementById(id).textContent = value; };
  const updateSummary = () => {
    const width = number('width');
    const height = number('height');
    const quantity = number('qty');
    fields.width.setCustomValidity(fields.width.value !== '' && width <= 0 ? 'Укажите положительную ширину.' : '');
    fields.height.setCustomValidity(fields.height.value !== '' && height <= 0 ? 'Укажите положительную высоту.' : '');
    if (width > 0 && height > 0 && (Math.max(width, height) > 6000 || Math.min(width, height) > 3210)) {
      fields.width.setCustomValidity('Максимальный формат — 6000 × 3210 мм. Другие размеры уточните у менеджера.');
    }
    setText('summaryType', fields.glassType.value);
    setText('summaryThickness', fields.thickness.value);
    setText('summaryShape', fields.shape.value);
    setText('summarySize', Math.max(0, width || 0) + ' × ' + Math.max(0, height || 0) + ' мм');
    setText('summaryQty', Math.max(1, quantity || 1) + ' шт.');
    const valid = ['width', 'height', 'qty'].every(name => fields[name].value !== '' && fields[name].validity.valid);
    setText('summaryArea', valid ? (width * height * quantity / 1000000).toLocaleString('ru-RU', {maximumFractionDigits: 4}) + ' м²' : 'Укажите размеры и количество');
  };
  ['glassType', 'thickness', 'shape', 'width', 'height', 'qty'].forEach(name => {
    fields[name].addEventListener('input', updateSummary);
    fields[name].addEventListener('change', updateSummary);
  });
  updateSummary();
  const goToCalculator = () => {
    document.getElementById('calculator').scrollIntoView({behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'instant' : 'smooth'});
  };
  document.querySelectorAll('[data-tempered-calculator]').forEach(button => button.addEventListener('click', goToCalculator));
  document.querySelectorAll('[data-tempered-type],[data-tempered-thickness]').forEach(button => button.addEventListener('click', event => {
    event.preventDefault();
    if (button.dataset.temperedType) fields.glassType.value = button.dataset.temperedType;
    if (button.dataset.temperedThickness) fields.thickness.value = button.dataset.temperedThickness;
    updateSummary();
    goToCalculator();
  }));
  const fileInput = form.querySelector('[type=file]');
  const fileStatus = form.querySelector('.filebox__status');
  const fileHint = document.getElementById('tempered-file-upload-hint');
  const sourceHint = fileHint.textContent.trim();
  fileInput.addEventListener('change', () => {
    const files = [...fileInput.files];
    if (files.length > 5 || files.some(file => file.size > 10 * 1024 * 1024 || !/\.(jpe?g|png|pdf|dwg|dxf)$/i.test(file.name))) {
      fileInput.value = '';
      fileStatus.textContent = 'Файл не выбран';
      fileHint.textContent = sourceHint;
      status.textContent = 'Выберите до 5 файлов размером до 10 МБ каждый в формате JPG, JPEG, PNG, PDF, DWG или DXF.';
      return;
    }
    fileStatus.textContent = files.length ? files.map(file => file.name).join(', ') : 'Файл не выбран';
    fileHint.textContent = sourceHint + (files.length ? ' При отправке приложите выбранные файлы к письму.' : '');
    status.textContent = '';
  });
  fields.client_telephone.addEventListener('input', () => fields.client_telephone.setCustomValidity(''));
  fields.client_fio.addEventListener('input', () => fields.client_fio.setCustomValidity(''));
  form.addEventListener('submit', event => {
    event.preventDefault();
    updateSummary();
    const digits = fields.client_telephone.value.replace(/\D/g, '');
    fields.client_telephone.setCustomValidity(digits.length < 7 || digits.length > 15 ? 'Укажите корректный номер телефона, от 7 до 15 цифр.' : '');
    fields.client_fio.setCustomValidity(fields.client_fio.value.trim() ? '' : 'Укажите ваше имя.');
    if (!form.reportValidity()) return;
    const data = new FormData(form);
    const files = [...fileInput.files].map(file => file.name);
    const body = [
      'Здравствуйте!', '', 'Заявка на расчёт закалённого стекла',
      'Вид стекла: ' + fields.glassType.value,
      'Толщина: ' + fields.thickness.value,
      'Форма: ' + fields.shape.value,
      'Обработка кромки: ' + fields.edge.value,
      'Ширина: ' + fields.width.value + ' мм',
      'Высота: ' + fields.height.value + ' мм',
      'Количество: ' + fields.qty.value + ' шт.',
      'Отверстия: ' + fields.holes.value + ' шт.',
      'Дополнительные опции: ' + (data.getAll('options[]').join(', ') || 'Нет'),
      'Площадь заготовок: ' + document.getElementById('summaryArea').textContent,
      '', 'Имя: ' + fields.client_fio.value.trim(),
      'Телефон: ' + fields.client_telephone.value.trim(),
      'Комментарий: ' + fields.client_quest.value.trim(),
      files.length ? 'Чертежи для приложения к письму: ' + files.join(', ') : ''
    ].filter(line => line !== undefined).join('\n');
    window.location.href = 'mailto:info@priorglass.ru?subject=' + encodeURIComponent('Расчёт закалённого стекла') + '&body=' + encodeURIComponent(body);
    status.textContent = 'Письмо с параметрами подготовлено. Завершите отправку в почтовой программе.' + (files.length ? ' Приложите выбранные чертежи к письму.' : '') + ' Если она не открылась, напишите на info@priorglass.ru или позвоните нам.';
  });
  const track = document.querySelector('.tempered-review-track');
  const buttons = [...document.querySelectorAll('[data-tempered-review]')];
  const updateButtons = () => {
    buttons[0].disabled = track.scrollLeft < 2;
    buttons[1].disabled = track.scrollLeft + track.clientWidth >= track.scrollWidth - 2;
  };
  buttons.forEach(button => button.addEventListener('click', () => {
    const step = track.firstElementChild.getBoundingClientRect().width + (parseFloat(getComputedStyle(track).gap) || 0);
    track.scrollBy({left: Number(button.dataset.temperedReview) * step, behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'instant' : 'smooth'});
  }));
  track.addEventListener('keydown', event => {
    if (event.target !== track || !['ArrowLeft', 'ArrowRight'].includes(event.key)) return;
    event.preventDefault();
    buttons[event.key === 'ArrowRight' ? 1 : 0].click();
  });
  track.addEventListener('scroll', updateButtons, {passive: true});
  new ResizeObserver(updateButtons).observe(track);
  updateButtons();
})();
