(() => {
  'use strict';
  document.querySelectorAll('#questions-form,#product-contact-form').forEach(form => {
    const phone = form.elements.phone;
    phone.addEventListener('input', () => phone.setCustomValidity(''));
    form.addEventListener('submit', event => {
      event.preventDefault();
      const digits = phone.value.replace(/\D/g, '');
      phone.setCustomValidity(digits.length < 7 || digits.length > 15 ? 'Укажите корректный номер телефона, от 7 до 15 цифр.' : '');
      if (!form.reportValidity()) return;
      const data = new FormData(form);
      const subject = form.dataset.subject;
      const body = ['Здравствуйте!', '', subject,
        'Имя: ' + String(data.get('name')).trim(),
        'Телефон: ' + phone.value.trim(), '',
        String(data.get('message')).trim()].join('\n');
      window.location.href = 'mailto:info@priorglass.ru?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(body);
      const status = form.querySelector('[role=status]');
      status.textContent = 'Завершите отправку в почтовой программе. Если она не открылась, напишите на info@priorglass.ru или позвоните нам.';
      status.hidden = false;
    });
  });
})();
