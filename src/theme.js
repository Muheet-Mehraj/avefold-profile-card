(() => {
  const system = matchMedia('(prefers-color-scheme: dark)');
  const root = document.documentElement;
  let preference;
  try { preference = localStorage.getItem('card-theme'); } catch {}

  function apply() {
    root.dataset.theme = preference || (system.matches ? 'dark' : 'light');
    document.querySelector('#theme')?.setAttribute('aria-pressed', root.dataset.theme === 'dark');
  }

  apply(); // Initialize before the first paint.
  system.addEventListener('change', apply);
  document.addEventListener('DOMContentLoaded', () => {
    apply();
    document.querySelector('#theme').onclick = () => {
      preference = root.dataset.theme === 'dark' ? 'light' : 'dark';
      apply();
      try { localStorage.setItem('card-theme', preference); } catch {}
    };
  });
})();
