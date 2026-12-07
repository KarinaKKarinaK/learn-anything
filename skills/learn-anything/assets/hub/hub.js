// Study hub behaviour. No dependencies.
// 1. marks the current page in the nav
// 2. highlights the section in view in the .sub row
// 3. remembers ticked boxes (input[type=checkbox][data-k]) in localStorage
// 4. draws skill map rows (.skill[data-level]) and labels them "n/5"
const page = location.pathname.split('/').pop() || 'index.html';
document.querySelectorAll('.nav a').forEach(a => {
  if (decodeURIComponent(a.getAttribute('href')) === decodeURIComponent(page)) a.classList.add('on');
});

document.querySelectorAll('input[type=checkbox][data-k]').forEach(c => {
  const k = 'study-hub:' + c.dataset.k;
  try { c.checked = localStorage.getItem(k) === '1'; } catch (e) {}
  c.addEventListener('change', () => { try { localStorage.setItem(k, c.checked ? '1' : '0'); } catch (e) {} });
});

document.querySelectorAll('.skill[data-level]').forEach(s => {
  const lv = Math.max(0, Math.min(5, Number(s.dataset.level) || 0));
  s.style.setProperty('--lv', lv);
  if (!s.querySelector('em')) { const e = document.createElement('em'); e.textContent = lv + '/5'; s.appendChild(e); }
});

const subs = [...document.querySelectorAll('.sub a[href^="#"]')];
if (subs.length && 'IntersectionObserver' in window) {
  const io = new IntersectionObserver(es => es.forEach(e => {
    if (e.isIntersecting) subs.forEach(a => a.classList.toggle('here', a.getAttribute('href') === '#' + e.target.id));
  }), { rootMargin: '-20% 0px -70% 0px' });
  subs.forEach(a => { const t = document.getElementById(a.getAttribute('href').slice(1)); if (t) io.observe(t); });
}
