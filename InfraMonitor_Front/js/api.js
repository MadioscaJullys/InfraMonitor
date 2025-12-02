const API_URL = "http://127.0.0.1:8000/api";

function getToken() {
  return localStorage.getItem("token");
}

async function apiGet(path) {
  let p = path;
  if (p.includes('?')) {
    const [base, qs] = p.split('?');
    const last = base.split('/').filter(Boolean).slice(-1)[0];
    let baseNorm = base;
    if (!baseNorm.endsWith('/') && last && isNaN(Number(last))) baseNorm = baseNorm + '/';
    p = baseNorm + '?' + qs;
  } else {
    const last = p.split('/').filter(Boolean).slice(-1)[0];
    if (!p.endsWith('/') && last && isNaN(Number(last))) {
      p = p + '/';
    }
  }

  const res = await fetch(API_URL + p, {
    headers: {
      "Content-Type": "application/json",
      "Authorization": "Bearer " + getToken(),
    },
  });

  if (!res.ok) {
    const err = await res.json().catch(() => ({}));
    throw new Error(err.detail || "Erro na requisição GET");
  }

  return await res.json();
}

async function apiPost(path, body) {
  let p = path;
  const last = p.split('/').filter(Boolean).slice(-1)[0];
  if (!p.endsWith('/') && last && isNaN(Number(last))) {
    p = p + '/';
  }

  const res = await fetch(API_URL + p, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      "Authorization": "Bearer " + getToken(),
    },
    body: JSON.stringify(body),
  });

  if (!res.ok) {
    const err = await res.json().catch(() => ({}));
    throw new Error(err.detail || "Erro na requisição POST");
  }

  return await res.json();
}

async function apiPut(path, body) {
  let p = path;
  const last = p.split('/').filter(Boolean).slice(-1)[0];
  if (!p.endsWith('/') && last && isNaN(Number(last))) {
    p = p + '/';
  }

  const res = await fetch(API_URL + p, {
    method: "PUT",
    headers: {
      "Content-Type": "application/json",
      "Authorization": "Bearer " + getToken(),
    },
    body: JSON.stringify(body),
  });

  if (!res.ok) {
    const errBody = await res.text().catch(() => null);
    let detail = "Erro na requisição PUT";
    try {
      const parsed = JSON.parse(errBody || "{}");
      detail = parsed.detail || parsed.message || errBody || detail;
    } catch (e) {
      detail = errBody || detail;
    }
    throw new Error(detail);
  }

  return await res.json();
}

async function apiDelete(path) {
  const res = await fetch(API_URL + path, {
    method: "DELETE",
    headers: {
      "Authorization": "Bearer " + getToken(),
    },
  });

  if (!res.ok) {
    const err = await res.json().catch(() => ({}));
    throw new Error(err.detail || "Erro ao deletar recurso");
  }

  return true;
}
