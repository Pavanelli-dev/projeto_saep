// utils.js — funções compartilhadas SAEP

function showToast(msg, type = 'info', duration = 4000) {
  const container = document.getElementById('toasts');
  if (!container) return;
  const t = document.createElement('div');
  t.className = `toast ${type}`;
  t.textContent = msg;
  container.appendChild(t);
  setTimeout(() => t.remove(), duration);
}

function clearErrors(formId) {
  document.querySelectorAll(`#${formId} .field-error`).forEach(el => el.textContent = '');
  document.querySelectorAll(`#${formId} .form-control`).forEach(el => el.classList.remove('error'));
}

function setFieldError(fieldId, msg) {
  const field = document.getElementById(fieldId);
  if (field) { field.classList.add('error'); }
  const errEl = document.getElementById(fieldId + 'Err');
  if (errEl) errEl.textContent = msg;
}

function formatDate(str) {
  if (!str) return '—';
  const [y, m, d] = str.split('-');
  return `${d}/${m}/${y}`;
}

// Bubble sort (conforme pedido — algoritmo de ordenação manual)
function bubbleSort(arr, key) {
  const a = [...arr];
  for (let i = 0; i < a.length - 1; i++) {
    for (let j = 0; j < a.length - 1 - i; j++) {
      if (a[j][key].toLowerCase() > a[j+1][key].toLowerCase()) {
        [a[j], a[j+1]] = [a[j+1], a[j]];
      }
    }
  }
  return a;
}

async function checkAuth() {
  try {
    const r = await fetch('/api/me');
    if (!r.ok) { window.location.href = '/pages/login.html'; return null; }
    return await r.json();
  } catch {
    window.location.href = '/pages/login.html';
    return null;
  }
}

async function doLogout() {
  await fetch('/api/logout', { method: 'POST' });
  window.location.href = '/pages/login.html';
}
