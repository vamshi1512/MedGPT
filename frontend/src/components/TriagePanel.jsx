export default function TriagePanel({ triage }) {
  if (!triage) return null;
  return (
    <div className="grid">
      <h3 className="panel-title">Triage Level</h3>
      <span className="pill">{triage}</span>
    </div>
  );
}
