import { Routes, Route } from 'react-router-dom'
import ScorerPage from './pages/ScorerPage'
import ScoreResultPage from './pages/ScoreResultPage'

export default function App() {
  return (
    <Routes>
      <Route path="/" element={<ScorerPage />} />
      <Route path="/result" element={<ScoreResultPage />} />
    </Routes>
  )
}
