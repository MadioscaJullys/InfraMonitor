// ===============================
// AUTENTICAÇÃO (LOGIN / LOGOUT)
// ===============================

// Salva o token JWT no navegador
function saveToken(token) {
  localStorage.setItem("token", token);
}

// Obtém token
function getToken() {
  return localStorage.getItem("token");
}

// Verifica se o usuário está logado
function isAuthenticated() {
  return !!localStorage.getItem("token");
}

// Logout
function logout() {
  localStorage.removeItem("token");
  window.location.href = "index.html";
}

// Função de login (usada no index.html)
async function login(username, password) {
  try {
    // Use the shared API_URL from `api.js` so requests go to `/api/...`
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

// Backwards-compatible alias expected by some pages
// Expose `authLogin` on the window so inline scripts can call it.
if (typeof window !== 'undefined') {
  window.authLogin = login;
  // Also expose `login` to the global scope to be safe.
  window.login = login;
}
