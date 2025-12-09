export default function SummaryPanel({ summary }) {
  if (!summary) return null;
  return (
    <div className="grid">
      <h3 className="panel-title">Clinical Summary</h3>
      <div className="summary-box">{summary}</div>
    </div>
  );
}
