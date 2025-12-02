let currentAlertStatus = 'aberto';

function switchTab(status) {
  currentAlertStatus = status;
  const openBtn = document.getElementById('tabOpen');
  const histBtn = document.getElementById('tabHistory');
  if (status === 'aberto') {
    openBtn.classList.remove('bg-gray-100','text-gray-700');
    openBtn.classList.add('bg-blue-600','text-white');
    histBtn.classList.remove('bg-blue-600','text-white');
    histBtn.classList.add('bg-gray-100','text-gray-700');
  } else {
    histBtn.classList.remove('bg-gray-100','text-gray-700');
    histBtn.classList.add('bg-blue-600','text-white');
    openBtn.classList.remove('bg-blue-600','text-white');
    openBtn.classList.add('bg-gray-100','text-gray-700');
  }
  loadAlerts(status);
}

function setupTabsAndLoad() {
  try {
    const openBtn = document.getElementById('tabOpen');
    const histBtn = document.getElementById('tabHistory');
    if (openBtn) openBtn.addEventListener('click', () => switchTab('aberto'));
    if (histBtn) histBtn.addEventListener('click', () => switchTab('resolvido'));
  } catch (e) {
    console.error('Error setting up tab handlers', e);
  }
  loadAlerts('aberto', 0);
}

if (document.readyState === 'loading') {
  document.addEventListener('DOMContentLoaded', setupTabsAndLoad);
} else {
  setupTabsAndLoad();
}

async function loadAlerts(status = 'aberto', offset = 0) {
  try {
    const limit = 50;
    const alerts = await apiGet(`/alerts?status=${encodeURIComponent(status)}&limit=${limit}&offset=${offset}`);

    const tbody = document.getElementById("alertsTable");
    tbody.innerHTML = "";

    const filtered = alerts.filter(a => (a.status || '').toLowerCase() === (status || '').toLowerCase());

    const countEl = document.getElementById('alertsCount');
    if (countEl) countEl.innerText = `${filtered.length} registros`;

    const pager = document.getElementById('alertsPager');
    if (pager) {
      pager.innerHTML = `
        <button id="prevPage" class="px-3 py-1 mr-2 rounded ${offset>0? 'bg-gray-200': 'bg-gray-100 text-gray-400'}" ${offset>0? '':'disabled'}>Anterior</button>
        <button id="nextPage" class="px-3 py-1 rounded ${filtered.length===limit? 'bg-gray-200':'bg-gray-100 text-gray-400'}" ${filtered.length===limit? '':'disabled'}>Próxima</button>
      `;
      if (offset>0) document.getElementById('prevPage').onclick = () => loadAlerts(status, Math.max(0, offset - limit));
      if (filtered.length===limit) document.getElementById('nextPage').onclick = () => loadAlerts(status, offset + limit);
    }

    filtered.forEach(a => {
      let message = a.mensagem;
      if (!message || String(message).trim().toLowerCase() === 'undefined') message = a.message;
      if (!message || String(message).trim().toLowerCase() === 'undefined') message = '-';

      const resolverBtn = (a.status === 'aberto')
        ? `<button class="px-3 py-1 bg-green-600 text-white rounded hover:bg-green-700" onclick="resolveAlert(${a.id})">Resolver</button>`
        : `<button class="px-3 py-1 bg-gray-300 text-gray-600 rounded" disabled>Resolvido</button>`;

      tbody.innerHTML += `
        <tr class="border-b">
          <td class="p-3">${a.id}</td>
          <td class="p-3">${a.device_id}</td>
          <td class="p-3">${message}</td>
          <td class="p-3">${new Date(a.data_hora).toLocaleString()}</td>
          <td class="p-3">${resolverBtn}</td>
        </tr>
      `;
    });

  } catch (err) {
    console.error(err);
    alert("Erro ao carregar alertas: " + err.message);
  }
}

async function resolveAlert(id) {
  if (!confirm("Marcar este alerta como resolvido?")) return;
  try {
    console.debug("Resolving alert", id);
    const updated = await apiPut(`/alerts/${id}/resolvido`, {});

    try {
      const tbody = document.getElementById('alertsTable');
      if (tbody) {
        const rows = Array.from(tbody.querySelectorAll('tr'));
        for (const r of rows) {
          const firstTd = r.querySelector('td');
          if (firstTd && String(firstTd.textContent).trim() === String(id)) {
            r.remove();
            break;
          }
        }
      }
      loadAlerts(currentAlertStatus);
    } catch (e) {
      loadAlerts(currentAlertStatus);
    }

    return updated;

  } catch (err) {
    console.error("Erro ao resolver alerta:", err);
    alert("Erro ao resolver alerta: " + (err.message || JSON.stringify(err)));
  }
}
