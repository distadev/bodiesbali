// Mobile menu for the static pages (the home page handles its own menu in app.js).
(function () {
  var menu = document.getElementById('menu');
  var nav = document.getElementById('nav');
  if (!menu || !nav) return;
  var labels = {
    en: ['Open menu', 'Close menu'],
    fr: ['Ouvrir le menu', 'Fermer le menu']
  };
  var lang = (document.documentElement.lang || 'en').slice(0, 2);
  var text = labels[lang] || labels.en;
  function setOpen(open) {
    nav.classList.toggle('open', open);
    menu.setAttribute('aria-expanded', String(open));
    menu.setAttribute('aria-label', open ? text[1] : text[0]);
  }
  menu.addEventListener('click', function () {
    setOpen(menu.getAttribute('aria-expanded') !== 'true');
  });
  nav.addEventListener('click', function (event) {
    if (event.target.closest('a')) setOpen(false);
  });
  document.addEventListener('keydown', function (event) {
    if (event.key === 'Escape' && menu.getAttribute('aria-expanded') === 'true') {
      setOpen(false);
      menu.focus();
    }
  });
})();
