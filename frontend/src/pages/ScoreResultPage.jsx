import { useState } from 'react'
import { useLocation, useNavigate } from 'react-router-dom'
import ScoreGauge from '../components/ScoreGauge'
import MetricCard from '../components/MetricCard'

export default function ScoreResultPage() {
  const { state } = useLocation()
  const navigate = useNavigate()
  const [chunksOpen, setChunksOpen] = useState(false)

  if (!state) {
    navigate('/')
    return null
  }

  const { geo_score, metrics, content_word_count, chunk_count, chunks } = state

  return (
    <div className="page">
      <button className="back-btn" onClick={() => navigate(-1)}>
        ← Back
      </button>

      <ScoreGauge score={geo_score} />

      <div className="score-meta">
        <span>{content_word_count.toLocaleString()} words</span>
        <span>{chunk_count} chunks analyzed</span>
      </div>

      <div className="metrics-list">
        {metrics.map((m) => (
          <MetricCard key={m.name} metric={m} />
        ))}
      </div>

      {chunks?.length > 0 && (
        <div className="chunks-section">
          <button
            className="chunks-toggle"
            onClick={() => setChunksOpen((o) => !o)}
          >
            {chunksOpen ? '▾' : '▸'} Content chunks ({chunks.length})
          </button>
          {chunksOpen && (
            <ol className="chunks-list">
              {chunks.map((chunk, i) => (
                <li key={i} className="chunk-item">
                  <span className="chunk-index">#{i + 1}</span>
                  <span className="chunk-wordcount">{chunk.split(' ').length}w</span>
                  <p className="chunk-text">{chunk}</p>
                </li>
              ))}
            </ol>
          )}
        </div>
      )}
    </div>
  )
}
