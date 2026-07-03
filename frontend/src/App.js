import { useEffect, useState } from "react";
import "@/App.css";
import axios from "axios";

const BACKEND_URL = process.env.REACT_APP_BACKEND_URL;
const API = `${BACKEND_URL}/api`;

function App() {
  const [healthy, setHealthy] = useState(false);

  useEffect(() => {
    const checkHealth = async () => {
      try {
        const res = await axios.get(`${API}/health`);
        if (res.data?.status === "ok") setHealthy(true);
      } catch (e) {
        console.error("health check failed", e);
      }
    };
    checkHealth();
  }, []);

  return (
    <main data-testid="hi-page" className="hi-page">
      <section className="hi-card">
        <span
          data-testid="hi-status-dot"
          className={`hi-dot ${healthy ? "hi-dot-ok" : "hi-dot-idle"}`}
          aria-hidden="true"
        />
        <h1 data-testid="hi-heading" className="hi-heading">
          Hi
        </h1>
        <p data-testid="hi-subtitle" className="hi-subtitle">
          {healthy ? "backend connected" : "connecting\u2026"}
        </p>
      </section>
    </main>
  );
}

export default App;
