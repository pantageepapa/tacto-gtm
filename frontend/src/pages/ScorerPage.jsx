import { useState } from 'react'
import { useNavigate } from 'react-router-dom'
import { useScores } from '../hooks/useScores'

export default function ScorerPage() {
  const [query, setQuery] = useState('')
  const [content, setContent] = useState('')
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState(null)
  const [saveName, setSaveName] = useState('')
  const [showSaveInput, setShowSaveInput] = useState(false)
  const navigate = useNavigate()
  const { entries, save, remove } = useScores()

  async function handleSubmit(e) {
    e.preventDefault()
    setError(null)
    setLoading(true)

    try {
      const res = await fetch('/score', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ content, query }),
      })

      if (!res.ok) {
        const data = await res.json()
        throw new Error(data.detail || 'Something went wrong')
      }

      const data = await res.json()
      navigate('/result', { state: data })
    } catch (err) {
      setError(err.message)
    } finally {
      setLoading(false)
    }
  }

  function handleSave() {
    if (!saveName.trim()) return
    save(saveName.trim(), content, query)
    setSaveName('')
    setShowSaveInput(false)
  }

  function handleLoad(entry) {
    setContent(entry.content)
    setQuery(entry.query)
  }

  return (
    <div className="page">
      <h1>GEO Blog Post Scorer</h1>
      <form onSubmit={handleSubmit} className="form">
        <label htmlFor="query">Target Query</label>
        <input
          id="query"
          type="text"
          placeholder="e.g. best project management tools for remote teams"
          value={query}
          onChange={(e) => setQuery(e.target.value)}
          required
        />

        <label htmlFor="content">Blog Post Content</label>
        <textarea
          id="content"
          rows={14}
          placeholder="Paste your full blog post here..."
          value={content}
          onChange={(e) => setContent(e.target.value)}
          required
        />

        {error && <p className="error">{error}</p>}

        <div className="form-actions">
          {showSaveInput ? (
            <div className="save-input-row">
              <input
                type="text"
                placeholder="Entry name..."
                value={saveName}
                onChange={(e) => setSaveName(e.target.value)}
                onKeyDown={(e) => e.key === 'Enter' && handleSave()}
                autoFocus
              />
              <button type="button" className="btn-secondary" onClick={handleSave}>
                Confirm
              </button>
              <button type="button" className="btn-ghost" onClick={() => setShowSaveInput(false)}>
                Cancel
              </button>
            </div>
          ) : (
            <button
              type="button"
              className="btn-secondary"
              onClick={() => setShowSaveInput(true)}
              disabled={!content && !query}
            >
              Save Input
            </button>
          )}

          <button type="submit" disabled={loading}>
            {loading ? 'Scoring...' : 'Score →'}
          </button>
        </div>
      </form>

      {entries.length > 0 && (
        <div className="saved-prompts">
          <p className="saved-prompts-label">Saved Inputs</p>
          <ul>
            {entries.map((e) => (
              <li key={e.id}>
                <div className="prompt-info">
                  <span className="prompt-name">{e.name}</span>
                  <span className="prompt-preview">{e.query}</span>
                  <span className="prompt-keywords">{e.content.slice(0, 50)}{e.content.length > 50 ? '…' : ''}</span>
                </div>
                <div className="prompt-actions">
                  <button type="button" className="btn-ghost" onClick={() => handleLoad(e)}>
                    Load
                  </button>
                  <button type="button" className="btn-ghost danger" onClick={() => remove(e.id)}>
                    ✕
                  </button>
                </div>
              </li>
            ))}
          </ul>
        </div>
      )}
    </div>
  )
}
