const API_BASE = process.env.REACT_APP_API_URL || 'http://localhost:8000'

export async function login(username, password) {
  const fd = new URLSearchParams();
  fd.append('username', username);
  fd.append('password', password);

  const res = await fetch(`${API_BASE}/auth/token`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
    body: fd
  });
  if (!res.ok) throw new Error('Login failed');
  return res.json();
}

export async function register(username, password) {
  const res = await fetch(`${API_BASE}/auth/register`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ username, password })
  });
  if (!res.ok) throw new Error('Register failed');
  return res.json();
}

export async function fetchIssues(token) {
  const res = await fetch(`${API_BASE}/issues`, { headers: { Authorization: `Bearer ${token}` } });
  return res.json();
}

export async function createIssue(token, payload) {
  const res = await fetch(`${API_BASE}/issues`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json', Authorization: `Bearer ${token}` },
    body: JSON.stringify(payload)
  });
  return res.json();
}
