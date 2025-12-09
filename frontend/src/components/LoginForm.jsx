import { useState } from "react";
import { login, register, setToken } from "../api";

export default function LoginForm({ onLoggedIn }) {
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [mode, setMode] = useState("login");
  const [error, setError] = useState("");

  async function handleSubmit(e) {
    e.preventDefault();
    setError("");
    try {
      const fn = mode === "login" ? login : register;
      const res = await fn(email, password);
      setToken(res.token);
      onLoggedIn();
    } catch (err) {
      setError(err.response?.data?.error || "Something went wrong");
    }
  }

  return (
    <div className="card auth-card">
      <h2 style={{ margin: 0, letterSpacing: "-0.02em" }}>
        MedGPT Clinician Portal
      </h2>
      <p className="muted" style={{ marginTop: 6 }}>
        {mode === "login" ? "Login" : "Create an account"} to continue.
      </p>
      <form onSubmit={handleSubmit} className="grid" style={{ marginTop: 12 }}>
        <div>
          <label>Email</label>
          <input
            type="email"
            value={email}
            onChange={(e) => setEmail(e.target.value)}
            required
            placeholder="you@clinic.com"
          />
        </div>
        <div>
          <label>Password</label>
          <input
            type="password"
            value={password}
            onChange={(e) => setPassword(e.target.value)}
            required
            placeholder="********"
          />
        </div>
        {error && <p className="error-text">{error}</p>}
        <div style={{ display: "flex", gap: 10, flexWrap: "wrap" }}>
          <button type="submit" className="btn">
            {mode === "login" ? "Login" : "Register & Login"}
          </button>
          <button
            type="button"
            className="btn secondary"
            onClick={() => setMode(mode === "login" ? "register" : "login")}
          >
            Switch to {mode === "login" ? "Register" : "Login"}
          </button>
        </div>
      </form>
    </div>
  );
}
