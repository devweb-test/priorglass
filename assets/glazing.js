(() => {
  'use strict';
  const phoneValid = (input) => {
    const digits = input.value.replace(/\D/g, '');
    input.setCustomValidity(digits.length < 7 || digits.length > 15 ? 'Укажите корректный номер телефона, от 7 до 15 цифр.' : '');
    return input.reportValidity();
  };
  const showMail = (subject, body, status) => {
    window.location.href = 'mailto:info@priorglass.ru?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(body);
    status.textContent = 'Завершите отправку в почтовой программе. Если она не открылась, напишите на info@priorglass.ru или позвоните нам.';
    status.hidden = false;
  };
  const calculator = document.getElementById('glazing-calculator');
  const phone = calculator.elements.user_tel;
  phone.addEventListener('input', () => phone.setCustomValidity(''));
  calculator.addEventListener('submit', event => {
    event.preventDefault();
    if (!calculator.reportValidity() || !phoneValid(phone)) return;
    const data = new FormData(calculator);
    const labels = {
      profil_type: {hot: 'Теплый', cold: 'Холодный'},
      type_building: {house: 'Частный дом', office: 'Офисное здание', shopping: 'Торговый центр', administrative: 'Административное здание', other: 'Другое'},
      installation: {Y: 'Нужны', N: 'Не нужны'}
    };
    const manufacturer = calculator.elements.manufacturer.selectedOptions[0].textContent;
    const body = [
      'Здравствуйте!', '', 'Расчет стоимости остекления здания',
      'Тип профиля: ' + labels.profil_type[data.get('profil_type')],
      'Производитель: ' + manufacturer,
      'Тип здания: ' + labels.type_building[data.get('type_building')],
      'Площадь остекления: ' + data.get('glass_area') + ' кв. м',
      'Монтажные работы: ' + labels.installation[data.get('installation')],
      '', 'Имя: ' + String(data.get('user_name')).trim(),
      'Телефон: ' + phone.value.trim()
    ].join('\n');
    showMail('Расчет стоимости остекления здания', body, calculator.querySelector('[role=status]'));
  });
  const questions = document.getElementById('questions-form');
  const questionPhone = questions.elements.phone;
  questionPhone.addEventListener('input', () => questionPhone.setCustomValidity(''));
  questions.addEventListener('submit', event => {
    event.preventDefault();
    if (!questions.reportValidity() || !phoneValid(questionPhone)) return;
    const data = new FormData(questions);
    const body = ['Здравствуйте!', '', 'Вопрос об остеклении здания',
      'Имя: ' + String(data.get('name')).trim(),
      'Телефон: ' + questionPhone.value.trim(), '',
      String(data.get('message')).trim()].join('\n');
    showMail('Вопрос об остеклении здания', body, questions.querySelector('[role=status]'));
  });
})();
