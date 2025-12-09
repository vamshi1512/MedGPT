import { useState } from "react";
import { createNote, getEntities } from "../api";

export default function PatientForm({ onResult }) {
  const [patientId, setPatientId] = useState("");
  const [note, setNote] = useState("");
  const [vitals, setVitals] = useState({
    heart_rate: "",
    systolic_bp: "",
    temperature: "",
    spo2: "",
  });
  const [consent, setConsent] = useState(false);
  const [loading, setLoading] = useState(false);

  async function handleSubmit(e) {
    e.preventDefault();
    if (!consent) {
      alert("Consent is required.");
      return;
    }
    setLoading(true);
    try {
      const payload = {
        patient_id: patientId || "UNKNOWN",
        note,
        vitals,
        consent,
      };
      const res = await createNote(payload);
      const entityRes = await getEntities(res.note_id);
      onResult({
        noteId: res.note_id,
        summary: res.summary,
        triage_level: res.triage_level,
        entities: entityRes.entities,
        phi_stats: res.phi_stats,
      });
    } catch (err) {
      console.error(err);
      const message =
        err.response?.data?.error ||
        err.message ||
        "Unable to create note. Is the backend running on http://localhost:8000?";
      alert(message);
    } finally {
      setLoading(false);
    }
  }

  function handleVitalChange(field, value) {
    setVitals((v) => ({ ...v, [field]: value }));
  }

  return (
    <form onSubmit={handleSubmit} className="grid">
      <div>
        <h3 className="panel-title">New Patient Note</h3>
        <p className="muted" style={{ margin: 0 }}>
          Provide the clinical note and key vitals to generate a summary.
        </p>
      </div>
      <div>
        <label>Patient ID</label>
        <input
          value={patientId}
          onChange={(e) => setPatientId(e.target.value)}
          placeholder="Optional"
        />
      </div>
      <div>
        <label>Clinical Note</label>
        <textarea
          value={note}
          onChange={(e) => setNote(e.target.value)}
          required
          placeholder="Chief complaint, relevant history, current symptoms..."
        />
      </div>
      <div>
        <label>Vitals</label>
        <div className="vital-row">
          <input
            placeholder="HR"
            value={vitals.heart_rate}
            onChange={(e) => handleVitalChange("heart_rate", e.target.value)}
          />
          <input
            placeholder="Systolic BP"
            value={vitals.systolic_bp}
            onChange={(e) => handleVitalChange("systolic_bp", e.target.value)}
          />
          <input
            placeholder="Temp °C"
            value={vitals.temperature}
            onChange={(e) => handleVitalChange("temperature", e.target.value)}
          />
          <input
            placeholder="SpO2"
            value={vitals.spo2}
            onChange={(e) => handleVitalChange("spo2", e.target.value)}
          />
        </div>
      </div>
      <div className="consent">
        <input
          type="checkbox"
          checked={consent}
          onChange={(e) => setConsent(e.target.checked)}
        />
        <span>I confirm that I have patient consent to process this data.</span>
      </div>
      <div>
        <button type="submit" className="btn" disabled={loading}>
          {loading ? "Processing..." : "Generate Summary & Triage"}
        </button>
      </div>
    </form>
  );
}
