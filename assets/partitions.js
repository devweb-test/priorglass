(() => {
  'use strict';
  const form = document.getElementById('questions-form');
  if (!form) return;
  const status = form.querySelector('.questions-status');
  form.addEventListener('submit', event => {
    event.preventDefault();
    if (!form.reportValidity()) return;
    const data = new FormData(form);
    const phone = String(data.get('phone')).replace(/\D/g, '');
    if (phone.length < 7 || phone.length > 15) {
      form.elements.phone.setCustomValidity('Укажите корректный номер телефона, от 7 до 15 цифр.');
      form.elements.phone.reportValidity();
      return;
    }
    const body = `Здравствуйте!\n\nВопрос о стеклянных перегородках\nИмя: ${String(data.get('name')).trim()}\nТелефон: ${String(data.get('phone')).trim()}\n\n${String(data.get('message')).trim()}`;
    window.location.href = `mailto:info@priorglass.ru?subject=${encodeURIComponent('Вопрос о стеклянных перегородках')}&body=${encodeURIComponent(body)}`;
    status.textContent = 'Завершите отправку в почтовой программе. Если она не открылась, напишите на info@priorglass.ru или позвоните нам.';
    status.hidden = false;
  });
  form.elements.phone.addEventListener('input', () => form.elements.phone.setCustomValidity(''));
})();
