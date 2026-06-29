import axios from "axios";

const BACKEND_URL = process.env.REACT_APP_BACKEND_URL;
export const API = `${BACKEND_URL}/api`;

const TOKEN_KEY = "dsa_token";

export const tokenStore = {
  get: () => localStorage.getItem(TOKEN_KEY),
  set: (t) => localStorage.setItem(TOKEN_KEY, t),
  clear: () => localStorage.removeItem(TOKEN_KEY),
};

export const apiClient = axios.create({ baseURL: API });

apiClient.interceptors.request.use((config) => {
  const t = tokenStore.get();
  if (t) config.headers.Authorization = `Bearer ${t}`;
  return config;
});

// ---- Auth ----
export const signup = (payload) => apiClient.post("/auth/signup", payload).then((r) => r.data);
export const login = (payload) => apiClient.post("/auth/login", payload).then((r) => r.data);
export const me = () => apiClient.get("/auth/me").then((r) => r.data);

// ---- Content ----
export const listTopics = () => apiClient.get("/topics").then((r) => r.data);
export const getTopic = (slug) => apiClient.get(`/topics/${slug}`).then((r) => r.data);

// ---- Progress ----
export const saveProgress = (payload) => apiClient.post("/progress", payload).then((r) => r.data);
export const getProgress = () => apiClient.get("/progress").then((r) => r.data);
export const getStreak = () => apiClient.get("/streak").then((r) => r.data);
export const saveCode = (payload) => apiClient.post("/code/save", payload).then((r) => r.data);
export const loadCode = (slug, title) =>
  apiClient.get(`/code/${slug}/${encodeURIComponent(title)}`).then((r) => r.data);

// ---- AI Tutor (streaming via fetch + SSE) ----
export async function streamTutor({ sessionId, message, context, onToken, onDone, onError }) {
  const token = tokenStore.get();
  try {
    const res = await fetch(`${API}/tutor/chat`, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
        Authorization: `Bearer ${token}`,
      },
      body: JSON.stringify({ session_id: sessionId, message, context }),
    });
    if (!res.ok || !res.body) {
      const text = await res.text().catch(() => "");
      onError?.(new Error(text || `HTTP ${res.status}`));
      return;
    }
    const reader = res.body.getReader();
    const decoder = new TextDecoder();
    let buffer = "";
    while (true) {
      const { value, done } = await reader.read();
      if (done) break;
      buffer += decoder.decode(value, { stream: true });
      // SSE events separated by \n\n
      let idx;
      while ((idx = buffer.indexOf("\n\n")) >= 0) {
        const raw = buffer.slice(0, idx);
        buffer = buffer.slice(idx + 2);
        if (!raw.startsWith("data:")) continue;
        const payload = raw.slice(5).replace(/^ /, "");
        if (payload === "[DONE]") {
          onDone?.();
          return;
        }
        if (payload.startsWith("[error:")) {
          onError?.(new Error(payload));
          return;
        }
        onToken?.(payload);
      }
    }
    onDone?.();
  } catch (e) {
    onError?.(e);
  }
}

export const tutorHistory = (sessionId) =>
  apiClient.get(`/tutor/history/${sessionId}`).then((r) => r.data);
