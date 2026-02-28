export default function MetricCard({ metric }) {
  const { name, weight, score, weighted_score, suggestion, debug_items } = metric
  const pct = Math.round(weight * 100)
  const barColor =
    score >= 70 ? '#22c55e' : score >= 40 ? '#f59e0b' : '#ef4444'

  const keywords = debug_items?.filter(
    (d) => d.startsWith('found:') || d.startsWith('missing:')
  )
  const links = debug_items?.filter((d) => d.startsWith('http'))

  return (
    <div className="metric-card">
      <div className="metric-header">
        <span className="metric-name">{name}</span>
        <span className="metric-weight">{pct}% weight</span>
        <span className="metric-score">{Math.round(score)}/100</span>
      </div>
      <div className="bar-track">
        <div
          className="bar-fill"
          style={{ width: `${score}%`, backgroundColor: barColor }}
        />
      </div>
      <p className="metric-contributes">Contributes {weighted_score.toFixed(1)} pts</p>
      {suggestion && (
        <div className="metric-suggestion">{suggestion}</div>
      )}

      {keywords?.length > 0 && (
        <div className="debug-keywords">
          {keywords.map((d) => {
            const found = d.startsWith('found:')
            const kw = d.slice(d.indexOf(':') + 1)
            return (
              <span key={d} className={`keyword-pill ${found ? 'found' : 'missing'}`}>
                {found ? '✓' : '✗'} {kw}
              </span>
            )
          })}
        </div>
      )}

      {links?.length > 0 && (
        <ul className="debug-links">
          {links.map((url) => (
            <li key={url}>
              <a href={url} target="_blank" rel="noopener noreferrer">{url}</a>
            </li>
          ))}
        </ul>
      )}
    </div>
  )
}
