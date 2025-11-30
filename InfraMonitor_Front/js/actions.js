// ===============================
// LOAD ACTION HISTORY
// ===============================

async function loadActions() {
  try {
    // Ajuste aqui caso sua rota tenha outro nome:
    const actions = await apiGet("/actions");

    const tbody = document.getElementById("actionsTable");
    tbody.innerHTML = "";

    actions.forEach(a => {
      tbody.innerHTML += `
        <tr class="border-b">
          <td class="p-3">${a.id}</td>
          <td class="p-3">${a.user_id || "-"}</td>
          <td class="p-3">${a.acao || a.action || "-"}</td>
          <td class="p-3">${new Date(a.data_hora).toLocaleString()}</td>
        </tr>
      `;
    });

  } catch (err) {
    console.error(err);
    alert("Erro ao carregar histórico de ações: " + err.message);
  }
}
