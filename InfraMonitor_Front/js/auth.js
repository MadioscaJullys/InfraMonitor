function saveToken(token) {
  localStorage.setItem("token", token);
}

function getToken() {
  return localStorage.getItem("token");
}

function isAuthenticated() {
  return !!localStorage.getItem("token");
}

function logout() {
  localStorage.removeItem("token");
  window.location.href = "index.html";
}

async function login(username, password) {
  try {
    const url = (typeof API_URL !== 'undefined') ? API_URL + '/auth/login' : 'http://127.0.0.1:8000/api/auth/login';
    const res = await fetch(url, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ username, password }),
    });

    if (!res.ok) {
      throw new Error("Usuário ou senha incorretos.");
    }

    const data = await res.json();

    if (!data.access_token) {
      throw new Error("Token não recebido do servidor.");
    }

    saveToken(data.access_token);
    window.location.href = "dashboard.html";

  } catch (err) {
    alert("Erro no login: " + err.message);
  }
}

if (typeof window !== 'undefined') {
  window.authLogin = login;
  window.login = login;
}
function saveToken(token) {
  localStorage.setItem("token", token);
}

function getToken() {
  return localStorage.getItem("token");
}

function isAuthenticated() {
  return !!localStorage.getItem("token");
}

function logout() {
  localStorage.removeItem("token");
  window.location.href = "index.html";
}
async function login(username, password) {
  try {
    const url = (typeof API_URL !== 'undefined') ? API_URL + '/auth/login' : 'http://127.0.0.1:8000/api/auth/login';
    const res = await fetch(url, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ username, password }),
    });

    if (!res.ok) {
      throw new Error("Usuário ou senha incorretos.");
    }

    const data = await res.json();

    if (!data.access_token) {
      throw new Error("Token não recebido do servidor.");
    }

    saveToken(data.access_token);
    window.location.href = "dashboard.html";

  } catch (err) {
    alert("Erro no login: " + err.message);
  }
}

if (typeof window !== 'undefined') {
  window.authLogin = login;
  window.login = login;
}
