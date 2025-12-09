import axios from "axios";

const API_BASE =
  import.meta.env.VITE_API_BASE || "http://localhost:8000";

let token = null;

export function setToken(t) {
  token = t;
}

function authHeaders() {
  return token
    ? {
        Authorization: `Bearer ${token}`,
      }
    : {};
}

export async function login(email, password) {
  const res = await axios.post(`${API_BASE}/auth/login`, { email, password });
  return res.data;
}

export async function register(email, password) {
  const res = await axios.post(`${API_BASE}/auth/register`, { email, password });
  return res.data;
}

export async function createNote(payload) {
  const res = await axios.post(`${API_BASE}/api/notes`, payload, {
    headers: authHeaders(),
  });
  return res.data;
}

export async function getEntities(noteId) {
  const res = await axios.get(`${API_BASE}/api/notes/${noteId}/entities`, {
    headers: authHeaders(),
  });
  return res.data;
}
