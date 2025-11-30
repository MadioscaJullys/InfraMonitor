// ===============================
// LOAD LOGS LIST
// ===============================

function getLogColor(category) {
  if (!category) return "text-gray-600";

  switch (category.toUpperCase()) {
    case "INFO":
      return "text-blue-600 font-semibold";
    case "WARNING":
      return "text-yellow-600 font-semibold";
    case "ERROR":
      return "text-red-600 font-semibold";
    default:
      return "text-gray-600";
  }
}

async function loadLogs() {
  try {
    const logs = await apiGet("/logs");

    const tbody = document.getElementById("logsTable");
    tbody.innerHTML = "";

    logs.forEach(log => {
      // Backend log schema uses `tipo` and `evento`.
      const category = log.tipo || log.categoria || "-";
      const message = log.evento || log.mensagem || "-";
      const colorClass = getLogColor(category);

      tbody.innerHTML += `
        <tr class="border-b">
          <td class="p-3">${log.id}</td>

          <td class="p-3">
            <span class="${colorClass}">
              ${category}
            </span>
          </td>

          <td class="p-3">${message}</td>

          <td class="p-3">
            ${new Date(log.data_hora).toLocaleString()}
          </td>
        </tr>
      `;
    });

  } catch (err) {
    console.error(err);
    alert("Erro ao carregar logs: " + err.message);
  }
}
