// ===============================
// DEVICES CRUD + MODAL CONTROLS
// ===============================

// ---------- MODAL CONTROLS ----------

function openModal(device = null) {
  const modal = document.getElementById("modal");
  modal.classList.remove("hidden");
  modal.classList.add("flex");

  // Se estiver editando
  if (device) {
    document.getElementById("modalTitle").innerText = "Editar Device";
    document.getElementById("deviceId").value = device.id;
    document.getElementById("hostname").value = device.hostname;
    document.getElementById("ip").value = device.ip;
    document.getElementById("tipo").value = device.tipo || "";
  } else {
    // Criar novo
    document.getElementById("modalTitle").innerText = "Novo Device";
    document.getElementById("deviceId").value = "";
    document.getElementById("hostname").value = "";
    document.getElementById("ip").value = "";
    document.getElementById("tipo").value = "";
  }
}

function closeModal() {
  const modal = document.getElementById("modal");
  modal.classList.add("hidden");
  modal.classList.remove("flex");
}



// ===============================
// LISTAR DEVICES
// ===============================

async function loadDevices() {
  try {
    const devices = await apiGet("/devices");

    const tbody = document.getElementById("devicesTable");
    tbody.innerHTML = "";

    devices.forEach(dev => {
      tbody.innerHTML += `
        <tr class="border-b">
          <td class="p-3">${dev.id}</td>
          <td class="p-3">${dev.hostname}</td>
          <td class="p-3">${dev.ip}</td>
          <td class="p-3">${dev.tipo || "-"}</td>
          <td class="p-3">
            ${dev.ativo 
              ? '<span class="text-green-600 font-bold">Online</span>' 
              : '<span class="text-red-600 font-bold">Offline</span>'}
          </td>
          <td class="p-3 space-x-2">
            <button class="px-3 py-1 bg-blue-600 text-white rounded hover:bg-blue-700"
              onclick="viewDevice(${dev.id})">
              Ver
            </button>

            <button class="px-3 py-1 bg-yellow-500 text-white rounded hover:bg-yellow-600"
              onclick='editDevice(${JSON.stringify(dev)})'>
              Editar
            </button>

            <button class="px-3 py-1 bg-red-600 text-white rounded hover:bg-red-700"
              onclick="deleteDevice(${dev.id})">
              Excluir
            </button>
          </td>
        </tr>
      `;
    });

  } catch (err) {
    console.error(err);
    alert("Erro ao carregar dispositivos: " + err.message);
  }
}



// ===============================
// VER DETALHES (REDIRECIONA)
// ===============================

function viewDevice(id) {
  window.location.href = `device_detail.html?id=${id}`;
}



// ===============================
// EDITAR (abre modal preenchido)
// ===============================

function editDevice(device) {
  openModal(device);
}



// ===============================
// SALVAR (CREATE + UPDATE)
// ===============================

async function saveDevice() {
  const id = document.getElementById("deviceId").value;
  const hostname = document.getElementById("hostname").value.trim();
  const ip = document.getElementById("ip").value.trim();
  const tipo = document.getElementById("tipo").value.trim();

  if (!hostname || !ip) {
    alert("Hostname e IP são obrigatórios.");
    return;
  }

  const payload = { hostname, ip, tipo };

  try {
    if (id) {
      // Atualizar
      await apiPut(`/devices/${id}`, payload);
    } else {
      // Criar
      await apiPost("/devices", payload);
    }

    loadDevices();

  } catch (err) {
    alert("Erro ao salvar: " + err.message);
  }
}



// ===============================
// EXCLUIR
// ===============================

async function deleteDevice(id) {
  if (!confirm("Tem certeza que deseja excluir este device?")) return;

  try {
    await apiDelete(`/devices/${id}`);
    loadDevices();
  } catch (err) {
    alert("Erro ao excluir: " + err.message);
  }
}
