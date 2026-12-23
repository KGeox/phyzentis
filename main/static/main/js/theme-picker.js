(function () {
  'use strict';
  const themes = ['blue', 'black', 'orange', 'purple', 'green', 'red', 'teal', 'indigo', 'pink', 'amber', 'cyan', 'forest', 'rose', 'sunset', 'slate', 'lavender'];
  const selectors = [...document.querySelectorAll('.theme-select')];
  if (!selectors.length) return;
  let saved = 'blue';
  try {
    const stored = localStorage.getItem('physim-theme');
    if (themes.includes(stored)) saved = stored;
  } catch (_) {}
  function applyTheme(theme, persist) {
    const selected = themes.includes(theme) ? theme : 'blue';
    document.documentElement.dataset.theme = selected;
    selectors.forEach(select => { select.value = selected; });
    if (persist) {
      try { localStorage.setItem('physim-theme', selected); } catch (_) {}
    }
  }
  applyTheme(saved, false);
  selectors.forEach(select => select.addEventListener('change', () => applyTheme(select.value, true)));
})();
