(() => {
  const root = document.documentElement;
  const button = document.querySelector('.theme-switch');
  if (!button) return;
  const key = 'portfolio-paulo-kaua-theme';
  const icon = button.querySelector('path');
  const meta = document.querySelector('meta[name="theme-color"]');
  const moon = 'M20.9 13.4A9 9 0 0 1 10.6 3.1 9 9 0 1 0 20.9 13.4Z';
  const sun = 'M12 3v2m0 14v2M3 12h2m14 0h2M5.6 5.6l1.4 1.4m10 10 1.4 1.4m0-12.8L17 7M7 17l-1.4 1.4M16 12a4 4 0 1 1-8 0 4 4 0 0 1 8 0Z';
  function apply(dark) {
    root.dataset.theme = dark ? 'dark' : 'light';
    button.setAttribute('aria-label', dark ? 'Ativar tema claro' : 'Ativar tema escuro');
    if (icon) icon.setAttribute('d', dark ? sun : moon);
    if (meta) meta.content = dark ? '#1c2119' : '#f5f3e9';
  }
  let dark = false;
  try { dark = localStorage.getItem(key) === 'dark'; } catch {}
  apply(dark);
  button.hidden = false;
  button.addEventListener('click', () => {
    dark = root.dataset.theme !== 'dark';
    apply(dark);
    try { localStorage.setItem(key, dark ? 'dark' : 'light'); } catch {}
  });
})();
