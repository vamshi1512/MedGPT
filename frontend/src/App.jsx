import { useState } from "react";
import LoginForm from "./components/LoginForm.jsx";
import PatientForm from "./components/PatientForm.jsx";
import SummaryPanel from "./components/SummaryPanel.jsx";
import TriagePanel from "./components/TriagePanel.jsx";
import EntityList from "./components/EntityList.jsx";
import { useEffect } from "react";

export default function App() {
  const [loggedIn, setLoggedIn] = useState(false);
  const [result, setResult] = useState(null);

  if (!loggedIn) {
    return <LoginForm onLoggedIn={() => setLoggedIn(true)} />;
  }

  return (
    <div className="app-shell">
      <div className="hero">
        <h1>MedGPT – Clinical Triage & Summary Assistant</h1>
        <p className="muted">
          Capture patient notes, redact PHI, summarize, and triage in seconds.
        </p>
      </div>

      <div className="grid">
        <div className="card">
          <PatientForm onResult={setResult} />
        </div>

        {result && (
          <div className="grid">
            <div className="card">
              <SummaryPanel summary={result.summary} />
            </div>
            <div className="card">
              <TriagePanel triage={result.triage_level} />
            </div>
            <div className="card">
              <EntityList
                entities={result.entities}
                phiStats={result.phi_stats}
              />
            </div>
          </div>
        )}
      </div>
    </div>
  );
}
