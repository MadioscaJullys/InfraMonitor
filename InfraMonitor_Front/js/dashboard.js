async function loadDashboard() {
  try {
    const devices = await apiGet("/devices");
    document.getElementById("totalDevices").innerText = devices.length;

    const online = devices.filter(d => d.ativo).length;
    const offline = devices.filter(d => !d.ativo).length;

    document.getElementById("onlineDevices").innerText = online;
    document.getElementById("offlineDevices").innerText = offline;

    const alerts = await apiGet("/alerts");
    const lastAlerts = alerts.slice(0, 5);

    const alertsList = document.getElementById("latestAlerts");
    alertsList.innerHTML = lastAlerts
      .map(a => `
        <li class="border-b pb-1">
          <strong>${a.mensagem || a.message || '-'}</strong>
          <div class="text-gray-500 text-sm">
            Dispositivo: ${a.device_id}
            <br>
            ${new Date(a.data_hora).toLocaleString()}
          </div>
        </li>
      `)
      .join("");

    const logs = await apiGet("/logs");
    const lastLogs = logs.slice(0, 5);

    const logsList = document.getElementById("latestLogs");
    logsList.innerHTML = lastLogs
      .map(l => {
        const category = l.tipo || l.categoria || "-";
        const message = l.evento || l.mensagem || "-";
        return `
        <li class="border-b pb-1">
          <strong>[${category}]</strong> ${message}
          <div class="text-gray-500 text-sm">
            ${new Date(l.data_hora).toLocaleString()}
          </div>
        </li>
      `
      })
      .join("");

  } catch (err) {
    console.error(err);
    alert("Erro ao carregar dashboard: " + err.message);
  }
}
