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
})();
