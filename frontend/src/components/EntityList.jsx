export default function EntityList({ entities, phiStats }) {
  if (!entities || entities.length === 0) return null;
  return (
    <div className="grid">
      <h3 className="panel-title">Extracted Entities</h3>
      <ul className="entity-list">
        {entities.map((e, idx) => (
          <li key={idx} className="entity-item">
            <span>{e.text}</span>
            <span className="entity-label">{e.label}</span>
          </li>
        ))}
      </ul>
      {phiStats && (
        <div>
          <h4 style={{ marginBottom: 6 }}>PHI Redaction Stats</h4>
          <div className="summary-box">
            <pre style={{ margin: 0 }}>
              {JSON.stringify(phiStats, null, 2)}
            </pre>
          </div>
        </div>
      )}
    </div>
  );
}
