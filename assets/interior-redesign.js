(() => {
  'use strict';
  // Presentation wrappers contain existing nodes only: no copy or fields are replaced.
  const main = document.querySelector('[id^="page-"]');
  if (main) main.classList.add('interior-content');
  const content = main?.querySelector('.content');
  if (main?.id === 'page-7' && content) {
    const heading = content.querySelector(':scope > h1');
    const video = content.querySelector('.offline-embed');
    const paragraphs = Array.from(content.querySelectorAll(':scope > p')).filter(p => p.textContent.trim() && !p.contains(video));
    if (heading && video && paragraphs.length) {
      const hero = document.createElement('div');
      hero.className = 'interior-about-hero';
      heading.before(hero);
      hero.append(heading, video, paragraphs.shift());
      const projects = document.createElement('div');
      projects.className = 'interior-about-projects';
      hero.after(projects);
      paragraphs.slice(0, 8).forEach(p => projects.append(p));
      const story = document.createElement('div');
      story.className = 'interior-about-story';
      projects.after(story);
      paragraphs.slice(8).forEach(p => story.append(p));
    }
  }
  if (main?.id === 'page-15') {
    main.querySelectorAll('table').forEach(table => {
      if (table.matches('.adr, .tel, .mail-table')) table.classList.add('interior-contact-details');
      if (table.querySelector('.wp-image-14980')) table.classList.add('interior-contact-portals');
    });
    const invitation = main.querySelector('img.wp-image-11701')?.closest('.wpb_text_column');
    invitation?.classList.add('interior-contact-invitation');
  }
  if (content && !main.classList.contains('content-wrapper')) {
    const heading = content.querySelector(':scope > h1');
    const intro = content.querySelector(':scope > .new-design') || content;
    const gallery = intro.querySelector(':scope > .gallery');
    if (heading && gallery) {
      const hero = document.createElement('div');
      hero.className = 'interior-hero';
      const copy = document.createElement('div');
      copy.className = 'interior-hero-copy';
      content.insertBefore(hero, heading);
      copy.appendChild(heading);
      while (intro.firstChild && intro.firstChild !== gallery) {
        if (intro === content) {
          const next = hero.nextSibling;
          if (!next || next === gallery) break;
          copy.appendChild(next);
        } else copy.appendChild(intro.firstChild);
      }
      hero.append(copy, gallery);
      gallery.querySelectorAll('img').forEach(image => { image.loading = 'eager'; });
    }
  }
  document.querySelectorAll('.content-box').forEach(box => {
    if (box.querySelector(':scope > .list_item')) box.classList.add('interior-card-grid');
  });
  document.querySelectorAll('.interior-content table').forEach(table => {
    if (table.classList.contains('interior-contact-details')) return;
    const scroll = document.createElement('div');
    scroll.className = 'interior-table-scroll';
    scroll.tabIndex = 0;
    table.before(scroll);
    scroll.appendChild(table);
  });
  // Keep the original logo concept and use the exact wordmark from the new homepage.
  document.querySelectorAll('.logo-box img, .new_logo img').forEach(img => {
    img.src = '../assets/priorglass-logo.svg';
    img.removeAttribute('srcset');
  });
  const hero = document.querySelector('.interior-hero-copy, .excerpt-content');
  const introPoints = hero?.querySelector(':scope > ul');
  if (introPoints && hero.parentElement.classList.contains('interior-hero')) {
    introPoints.classList.add('interior-intro-points');
    hero.parentElement.after(introPoints);
  }
  if (hero) {
    const button = document.createElement('button');
    button.type = 'button';
    button.className = 'page-hero-action';
    button.dataset.inquiry = document.querySelector('h1').textContent.trim();
    button.textContent = 'Рассчитать стоимость';
    button.insertAdjacentHTML('beforeend', '<svg aria-hidden="true" class="icon" fill="none" width="24" height="24" viewBox="0 0 24 24" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M6 18 18 6M6 6h12v12"/></svg>');
    hero.appendChild(button);
  }
  const headings = [...document.querySelectorAll('#main h2')].filter(h => !h.closest('dialog'));
  const intro = document.querySelector('.interior-hero, .excerpt-content, .tripleks__row');
  if (intro && headings.length > 3) {
    const nav = document.createElement('nav');
    nav.className = 'page-section-nav';
    nav.setAttribute('aria-label', 'Разделы страницы');
    headings.slice(0, 7).forEach((heading, i) => {
      heading.id ||= `page-section-${i + 1}`;
      const link = document.createElement('a');
      link.href = '#' + heading.id;
      link.textContent = heading.textContent.trim();
      nav.appendChild(link);
    });
    intro.after(nav);
  }
})();

(() => {
  'use strict';
  const menu = document.querySelector('#mobile-nav');
  const toggle = document.querySelector('.menu-toggle');
  const desktop = window.matchMedia('(min-width: 1201px)');
  const hoveredBranches = new WeakSet();
  const branchToggle = item => item.querySelector(':scope > .nav-row > .submenu-toggle');
  const closeBranch = item => {
    [item, ...item.querySelectorAll('.has-dropdown')].forEach(branch => {
      const button = branchToggle(branch);
      if (!button) return;
      branch.classList.remove('is-open');
      hoveredBranches.delete(branch);
      button.setAttribute('aria-expanded', 'false');
      document.getElementById(button.getAttribute('aria-controls')).hidden = true;
    });
  };
  const closeDropdowns = root => root.querySelectorAll('.nav-level-0 > .has-dropdown').forEach(closeBranch);
  const openBranch = (item, fromHover = false) => {
    [...item.parentElement.children].filter(sibling => sibling !== item && sibling.classList.contains('has-dropdown')).forEach(closeBranch);
    const button = branchToggle(item);
    const panel = document.getElementById(button.getAttribute('aria-controls'));
    item.classList.add('is-open');
    if (fromHover) hoveredBranches.add(item);
    else hoveredBranches.delete(item);
    button.setAttribute('aria-expanded', 'true');
    panel.hidden = false;
    panel.classList.remove('align-left');
    if (desktop.matches && panel.parentElement.closest('.nav-dropdown') && panel.getBoundingClientRect().right > innerWidth - 12) panel.classList.add('align-left');
  };
  document.querySelectorAll('.desktop-nav, .mobile-nav').forEach(nav => {
    nav.addEventListener('click', event => {
      const button = event.target.closest('.submenu-toggle');
      if (!button) return;
      event.preventDefault();
      const item = button.closest('.has-dropdown');
      if (button.getAttribute('aria-expanded') === 'true' && !hoveredBranches.has(item)) closeBranch(item);
      else openBranch(item);
    });
    nav.querySelectorAll('.has-dropdown').forEach(item => {
      item.addEventListener('pointerenter', event => {
        if (desktop.matches && nav.classList.contains('desktop-nav') && event.pointerType !== 'touch') openBranch(item, true);
      });
      item.addEventListener('pointerleave', event => {
        if (desktop.matches && nav.classList.contains('desktop-nav') && event.pointerType !== 'touch' && !item.contains(document.activeElement)) closeBranch(item);
      });
    });
    nav.addEventListener('focusout', () => {
      setTimeout(() => { if (!nav.contains(document.activeElement) && !nav.matches(':hover')) closeDropdowns(nav); }, 0);
    });
  });
  const closeMenu = () => {
    toggle.setAttribute('aria-expanded', 'false');
    toggle.setAttribute('aria-label', 'Открыть меню');
    menu.hidden = true;
    closeDropdowns(menu);
  };
  toggle.addEventListener('click', () => {
    const open = toggle.getAttribute('aria-expanded') !== 'true';
    toggle.setAttribute('aria-expanded', String(open));
    toggle.setAttribute('aria-label', open ? 'Закрыть меню' : 'Открыть меню');
    menu.hidden = !open;
  });
  menu.addEventListener('click', event => {
    if (event.target.closest('a')) closeMenu();
  });
  document.addEventListener('keydown', event => {
    if (event.key !== 'Escape') return;
    const branch = document.activeElement.closest('.has-dropdown.is-open');
    if (branch) {
      event.preventDefault();
      closeBranch(branch);
      branchToggle(branch).focus();
    } else {
      closeDropdowns(document.querySelector('.desktop-nav'));
      const wasOpen = !menu.hidden;
      closeMenu();
      if (wasOpen) toggle.focus();
    }
  });
  document.addEventListener('pointerdown', event => {
    if (!event.target.closest('.desktop-nav')) closeDropdowns(document.querySelector('.desktop-nav'));
    if (!event.target.closest('.header')) closeMenu();
  });
  desktop.addEventListener('change', () => {
    closeMenu();
    closeDropdowns(document.querySelector('.desktop-nav'));
  });

  const dialog = document.querySelector('#inquiry-dialog');
  const form = document.querySelector('#inquiry-form');
  const title = document.querySelector('#inquiry-title');
  const status = document.querySelector('.form-status');
  let lastTrigger;
  document.querySelectorAll('[data-inquiry]').forEach(trigger => {
    trigger.addEventListener('click', () => {
      lastTrigger = trigger;
      title.textContent = trigger.dataset.inquiry;
      status.hidden = true;
      dialog.showModal();
      document.body.classList.add('modal-open');
    });
  });
  document.querySelector('.dialog-close').addEventListener('click', () => dialog.close());
  dialog.addEventListener('click', event => { if (event.target === dialog) {
    const rect = dialog.getBoundingClientRect();
    if (event.clientX < rect.left || event.clientX > rect.right || event.clientY < rect.top || event.clientY > rect.bottom) dialog.close();
  }});
  dialog.addEventListener('close', () => {
    document.body.classList.remove('modal-open');
    lastTrigger?.focus();
  });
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
    const body = `Здравствуйте!\n\n${title.textContent}\nИмя: ${String(data.get('name')).trim()}\nТелефон: ${String(data.get('phone')).trim()}\n\n${String(data.get('message')).trim()}`;
    const url = `mailto:info@priorglass.ru?subject=${encodeURIComponent('Заявка с сайта: ' + title.textContent)}&body=${encodeURIComponent(body)}`;
    window.location.href = url;
    status.textContent = 'Завершите отправку в почтовой программе. Если она не открылась, напишите на info@priorglass.ru или позвоните нам.';
    status.hidden = false;
  });
  form.elements.phone.addEventListener('input', () => form.elements.phone.setCustomValidity(''));
})();

(() => {
  'use strict';
  const root = document.getElementById('main');
  const reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const behavior = reduced ? 'instant' : 'smooth';
  const chevron = direction => `<svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="${direction < 0 ? 'm15 5-7 7 7 7' : 'm9 5 7 7-7 7'}"/></svg>`;
  const magnifier = () => '<svg class="icon" aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"><circle cx="10" cy="10" r="6.5"/><path d="m15 15 6 6M7 10h6m-3-3v6"/></svg>';
  root.querySelectorAll('.document-caption').forEach(caption => {
    if (!caption.querySelector('.icon')) caption.insertAdjacentHTML('beforeend', magnifier());
  });
  const certificates = [
    ['Закалённое стекло', 'Стекло толщиной 4–19 мм. ГОСТ 30698-2014.'],
    ['Стемалит', 'Закалённое эмалированное стекло. ГОСТ 33891-2016.'],
    ['Стеклопакеты', 'Одно-, двух- и трёхкамерные стеклопакеты. ГОСТ 24866-2014.'],
    ['Триплекс', 'Многослойное безопасное стекло. ГОСТ 30826-2014.']
  ];
  root.querySelectorAll('.sert-work .document-open').forEach((link, i) => {
    const [title, description] = certificates[i];
    link.dataset.caption = title;
    const caption = document.createElement('span');
    caption.className = 'document-caption';
    const copy = document.createElement('span');
    copy.textContent = title;
    const details = document.createElement('small');
    details.textContent = description;
    copy.appendChild(details);
    caption.appendChild(copy);
    caption.insertAdjacentHTML('beforeend', magnifier());
    link.appendChild(caption);
  });

  // Native sliders preserve the original sequence of projects and scans.
  root.querySelectorAll('.bxslider, .reviews-wrapper').forEach(track => {
    track.tabIndex = 0;
    track.setAttribute('aria-label', track.closest('.sert-work') ? 'Сертификаты' : track.matches('.reviews-wrapper') ? 'Отзывы заказчиков' : 'Фотографии выполненных работ');
    let controls = track.parentElement.querySelector(':scope > .custom-controls');
    if (!controls) {
      controls = document.createElement('div');
      controls.className = 'page-slider-controls';
      controls.innerHTML = '<button type="button" class="custom-prev"></button><button type="button" class="custom-next"></button>';
    }
    controls.querySelectorAll('br').forEach(br => br.remove());
    track.before(controls);
    const buttons = [...controls.querySelectorAll('button')];
    buttons.forEach((button, i) => {
      button.innerHTML = chevron(i ? 1 : -1);
      button.setAttribute('aria-label', i ? 'Следующий слайд' : 'Предыдущий слайд');
      button.type = 'button';
    });
    const update = () => {
      controls.hidden = track.scrollWidth <= track.clientWidth + 3;
      buttons[0].disabled = track.scrollLeft < 3;
      buttons[1].disabled = track.scrollLeft + track.clientWidth >= track.scrollWidth - 3;
    };
    const move = direction => {
      const first = track.firstElementChild;
      track.scrollBy({left: direction * (first.getBoundingClientRect().width + (parseFloat(getComputedStyle(track).gap) || 0)), behavior});
    };
    buttons.forEach((button, i) => button.addEventListener('click', () => move(i ? 1 : -1)));
    track.addEventListener('scroll', update, {passive: true});
    track.addEventListener('keydown', event => {
      if (event.target !== track || !['ArrowLeft', 'ArrowRight'].includes(event.key)) return;
      event.preventDefault();
      move(event.key === 'ArrowRight' ? 1 : -1);
    });
    new ResizeObserver(update).observe(track);
    update();
  });

  root.querySelectorAll('.accordion-header').forEach((heading, i) => {
    const answer = heading.nextElementSibling;
    if (!answer) return;
    answer.classList.add('accordion-answer');
    answer.id ||= `faq-answer-${i + 1}`;
    answer.hidden = true;
    heading.setAttribute('role', 'button');
    heading.tabIndex = 0;
    heading.setAttribute('aria-controls', answer.id);
    heading.setAttribute('aria-expanded', 'false');
    const toggle = () => {
      const open = heading.getAttribute('aria-expanded') !== 'true';
      heading.setAttribute('aria-expanded', String(open));
      answer.hidden = !open;
    };
    heading.addEventListener('click', toggle);
    heading.addEventListener('keydown', event => {
      if (event.key === 'Enter' || event.key === ' ') { event.preventDefault(); toggle(); }
    });
  });

  root.querySelectorAll('a.popup[href^="#"]').forEach(link => link.addEventListener('click', event => {
    const dialog = document.getElementById('source-' + link.getAttribute('href').slice(1));
    if (!dialog) return;
    event.preventDefault();
    dialog.showModal();
    document.body.classList.add('modal-open');
    dialog.addEventListener('close', () => { document.body.classList.remove('modal-open'); link.focus({preventScroll: true}); }, {once: true});
  }));
  root.querySelectorAll('.legacy-dialog').forEach(dialog => {
    dialog.querySelector('.legacy-close').addEventListener('click', () => dialog.close());
    dialog.addEventListener('click', event => {
      if (event.target !== dialog) return;
      const r = dialog.getBoundingClientRect();
      if (event.clientX < r.left || event.clientX > r.right || event.clientY < r.top || event.clientY > r.bottom) dialog.close();
    });
  });
  root.querySelectorAll('form').forEach(form => {
    const note = document.createElement('p');
    note.className = 'form-delivery-note';
    note.textContent = 'Заявка откроется в вашей почтовой программе. Чертежи можно приложить к письму перед отправкой.';
    form.appendChild(note);
    form.addEventListener('submit', event => {
      event.preventDefault();
      let result = form.querySelector('.form-result');
      if (!result) { result = document.createElement('p'); result.className = 'form-result'; result.setAttribute('role', 'status'); form.appendChild(result); }
      const phone = form.querySelector('input[type="tel"]');
      const name = form.querySelector('input[name="client_fio"],input[name="user_name"],input[name="your-name"]');
      if (name && !name.value.trim()) { result.textContent = 'Укажите ваше имя.'; name.focus(); return; }
      if (phone && (phone.value.replace(/\D/g, '').length < 10 || phone.value.replace(/\D/g, '').length > 15)) { result.textContent = 'Укажите корректный номер телефона.'; phone.focus(); return; }
      const consent = form.querySelector('input[type=checkbox]');
      if (consent && !consent.checked) { result.textContent = 'Подтвердите согласие на обработку персональных данных.'; consent.focus(); return; }
      if (!form.reportValidity()) return;
      const fields = [...form.querySelectorAll('input,textarea,select')].filter(input => !input.closest('[data-cap],.form-field-hidden') && !['hidden','checkbox','file','submit'].includes(input.type) && (input.type !== 'radio' || input.checked) && input.value.trim());
      const body = fields.map(input => {
        const label = input.getAttribute('placeholder') || input.closest('label')?.textContent.trim() || input.name;
        return `${label}: ${input.value}`;
      }).join('\n');
      window.location.href = `mailto:info@priorglass.ru?subject=${encodeURIComponent('Заявка: ' + document.querySelector('h1').textContent.trim())}&body=${encodeURIComponent(body)}`;
      result.textContent = 'Завершите отправку в почтовой программе. Выбранные файлы приложите к письму. Если программа не открылась, напишите на info@priorglass.ru.';
    });
  });

  const tabs = [...root.querySelectorAll('.vc_tta-tab>a')];
  const selectContactTab = index => tabs.forEach((tab, i) => {
    const active = i === index;
    tab.parentElement.classList.toggle('vc_active', active);
    tab.setAttribute('aria-selected', String(active));
    tab.tabIndex = active ? 0 : -1;
    const panel = document.getElementById(tab.getAttribute('href').slice(1));
    panel.classList.toggle('vc_active', active);
    panel.hidden = !active;
  });
  if (tabs.length) {
    tabs[0].parentElement.parentElement.setAttribute('role', 'tablist');
    tabs.forEach((tab, i) => {
      tab.setAttribute('role', 'tab');
      tab.setAttribute('aria-controls', tab.getAttribute('href').slice(1));
      tab.addEventListener('click', event => { event.preventDefault(); selectContactTab(i); });
      tab.addEventListener('keydown', event => {
        if (!['ArrowLeft','ArrowRight','Home','End'].includes(event.key)) return;
        event.preventDefault();
        const next = event.key === 'Home' ? 0 : event.key === 'End' ? tabs.length - 1 : (i + (event.key === 'ArrowRight' ? 1 : -1) + tabs.length) % tabs.length;
        selectContactTab(next); tabs[next].focus();
      });
    });
    selectContactTab(0);
  }
  const requisites = document.getElementById('spoiler2');
  if (requisites) {
    const trigger = requisites.previousElementSibling;
    trigger.classList.add('requisites-toggle');
    trigger.href = '#spoiler2';
    trigger.setAttribute('aria-expanded', 'false');
    trigger.addEventListener('click', event => { event.preventDefault(); requisites.hidden = !requisites.hidden; trigger.setAttribute('aria-expanded', String(!requisites.hidden)); });
  }
  const portalHeading = root.querySelector('.interior-contact-portals')?.closest('.wpb_wrapper')?.querySelector(':scope > p');
  if (portalHeading) { portalHeading.classList.add('portal-source-heading'); portalHeading.setAttribute('role','heading'); portalHeading.setAttribute('aria-level','2'); }
  const portalTable = root.querySelector('.interior-contact-portals');
  if (portalTable) {
    const rows = [...portalTable.rows];
    const grid = document.createElement('div');
    grid.className = 'portal-grid';
    [...rows[0].cells].forEach((cell, i) => {
      const card = document.createElement('div');
      const image = cell.querySelector('img');
      image.className = 'portal-logo';
      image.removeAttribute('srcset');
      image.removeAttribute('sizes');
      const caption = document.createElement('span');
      caption.textContent = rows[1].cells[i].textContent.trim();
      image.alt = caption.textContent;
      card.append(image, caption);
      grid.appendChild(card);
    });
    (portalTable.closest('.interior-table-scroll') || portalTable).replaceWith(grid);
  }
  const manufacturer = root.querySelector('.text-manufacturer');
  if (manufacturer) {
    const value = manufacturer.querySelector('#value-manufacturer');
    const list = manufacturer.querySelector('.list-manufacturer');
    const button = document.createElement('button');
    button.className = 'manufacturer-select';button.type = 'button';
    button.setAttribute('aria-expanded', 'false');
    value.replaceWith(button);button.appendChild(value);list.hidden = true;
    button.addEventListener('click', () => { list.hidden = !list.hidden; button.setAttribute('aria-expanded', String(!list.hidden)); });
    list.querySelectorAll('li').forEach(item => {
      item.tabIndex = 0;
      const select = () => { value.textContent = item.textContent; document.getElementById('manufacturer').value = item.dataset.value; list.hidden = true; button.setAttribute('aria-expanded','false'); button.focus(); };
      item.addEventListener('click', select);
      item.addEventListener('keydown', event => { if (event.key === 'Enter' || event.key === ' ') { event.preventDefault(); select(); } });
    });
    document.addEventListener('click', event => { if (!manufacturer.contains(event.target)) { list.hidden = true; button.setAttribute('aria-expanded','false'); } });
    manufacturer.addEventListener('keydown', event => { if (event.key === 'Escape') { list.hidden = true; button.setAttribute('aria-expanded','false'); button.focus(); } });
  }
  root.querySelectorAll('.offline-map').forEach(box => {
    const note = box.querySelector('.offline-widget-note');
    const link = document.createElement('a');
    link.href = 'https://priorglass.ru/kontakty/';link.target = '_blank';link.rel = 'noopener';link.textContent = 'Открыть карту на сайте';note.appendChild(link);
    const retry = document.createElement('button');retry.type = 'button';retry.textContent = 'Загрузить карту';note.appendChild(retry);
    const load = () => {
      box.querySelectorAll('script,iframe').forEach(el => el.remove());
      const script = document.createElement('script');script.async = true;script.src = box.dataset.mapSrc;box.appendChild(script);
    };
    const observer = new MutationObserver(() => {
      const frame = box.querySelector('iframe');
      if (frame && !frame.dataset.observed) { frame.dataset.observed = 'true';frame.title = 'Карта расположения производства Приоргласс';frame.addEventListener('load', () => { if (box.dataset.legacyUnavailable !== 'true') note.hidden = true;else frame.style.visibility = 'hidden'; }); }
    });
    observer.observe(box,{childList:true,subtree:true});
    retry.addEventListener('click',load);
    const visible = new IntersectionObserver(entries => {
      if (entries.some(entry => entry.isIntersecting)) { visible.disconnect(); load(); }
    }, {rootMargin:'100px'});
    visible.observe(box);
  });
})();
