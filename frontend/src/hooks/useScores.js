import { useState } from 'react'

const STORAGE_KEY = 'saved_scorer_inputs'

function load() {
  try {
    return JSON.parse(localStorage.getItem(STORAGE_KEY)) ?? []
  } catch {
    return []
  }
}

function persist(entries) {
  localStorage.setItem(STORAGE_KEY, JSON.stringify(entries))
}

export function useScores() {
  const [entries, setEntries] = useState(load)

  function save(name, content, query) {
    const entry = {
      id: String(Date.now()),
      name,
      content,
      query,
      saved_at: new Date().toISOString(),
    }
    const updated = [entry, ...entries]
    persist(updated)
    setEntries(updated)
  }

  function remove(id) {
    const updated = entries.filter((e) => e.id !== id)
    persist(updated)
    setEntries(updated)
  }

  return { entries, save, remove }
}
