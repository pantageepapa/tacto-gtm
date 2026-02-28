export default function ScoreGauge({ score }) {
  const color =
    score >= 70 ? '#22c55e' : score >= 40 ? '#f59e0b' : '#ef4444'
  const label =
    score >= 70 ? 'Strong GEO Score' : score >= 40 ? 'Fair GEO Score' : 'Weak GEO Score'

  return (
    <div className="score-gauge">
      <div className="score-circle" style={{ borderColor: color }}>
        <span className="score-number" style={{ color }}>{score}</span>
        <span className="score-denom">/100</span>
      </div>
      <p className="score-label" style={{ color }}>{label}</p>
    </div>
  )
}
