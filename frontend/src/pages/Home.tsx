import { useState, useEffect } from 'react'
import { useNavigate } from 'react-router-dom'
import { Header } from '@/components/Header'
import { api } from '@/api/client'
import type { ProblemListItem } from '@/types'

export function Home() {
  const [problems, setProblems] = useState<ProblemListItem[]>([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState<string | null>(null)
  const [starting, setStarting] = useState<number | null>(null)
  const navigate = useNavigate()

  useEffect(() => {
    api.listProblems()
      .then(setProblems)
      .catch((e) => setError(e.message))
      .finally(() => setLoading(false))
  }, [])

  const handleStart = async (problemId: number) => {
    setStarting(problemId)
    setError(null)
    try {
      const session = await api.createSession(problemId)
      navigate(`/assessment/${session.session_token}`)
    } catch (e) {
      setError(e instanceof Error ? e.message : 'Failed to start session')
      setStarting(null)
    }
  }

  return (
    <>
      <Header />
      <div className="container">
        <h2 style={{ marginBottom: 24 }}>Available Problems</h2>

        {error && (
          <div style={{ padding: 16, background: '#7f1d1d', borderRadius: 8, marginBottom: 20 }}>
            {error}
          </div>
        )}

        {loading ? (
          <div className="empty-state">Loading problems...</div>
        ) : problems.length === 0 ? (
          <div className="empty-state">
            <h3>No problems available</h3>
            <p>Check back later for new challenges.</p>
          </div>
        ) : (
          <div style={{ display: 'flex', flexDirection: 'column', gap: 12 }}>
            {problems.map((problem) => (
              <div key={problem.id} className="card" style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
                <div>
                  <h3 style={{ marginBottom: 8 }}>{problem.title}</h3>
                  <div style={{ display: 'flex', gap: 16, fontSize: 14, color: '#9ca3af' }}>
                    <span
                      style={{
                        padding: '2px 8px',
                        borderRadius: 4,
                        fontSize: 12,
                        fontWeight: 600,
                        textTransform: 'uppercase',
                        background: problem.difficulty === 'easy' ? '#10b981' : problem.difficulty === 'medium' ? '#f59e0b' : '#ef4444',
                        color: problem.difficulty === 'medium' ? 'black' : 'white',
                      }}
                    >
                      {problem.difficulty}
                    </span>
                    <span>⏱️ {Math.floor(problem.time_limit_sec / 60)} min</span>
                  </div>
                </div>
                <button
                  className="btn btn-primary"
                  onClick={() => handleStart(problem.id)}
                  disabled={starting === problem.id}
                >
                  {starting === problem.id ? 'Starting...' : 'Start'}
                </button>
              </div>
            ))}
          </div>
        )}
      </div>
    </>
  )
}

