import { useState, useEffect } from 'react'
import { useNavigate } from 'react-router-dom'
import { Header } from '@/components/Header'
import { api } from '@/api/client'
import { useAuthStore } from '@/store/auth'
import type { DrillAssignment } from '@/types'

export function Drills() {
  const [drills, setDrills] = useState<DrillAssignment[]>([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState<string | null>(null)
  const [starting, setStarting] = useState<number | null>(null)
  const navigate = useNavigate()
  const { isAuthenticated } = useAuthStore()

  useEffect(() => {
    if (!isAuthenticated()) {
      navigate('/login')
      return
    }

    api.getDrills()
      .then(setDrills)
      .catch((e) => setError(e.message))
      .finally(() => setLoading(false))
  }, [isAuthenticated, navigate])

  const handleStart = async (drill: DrillAssignment) => {
    setStarting(drill.id)
    setError(null)
    try {
      const session = await api.createSession(drill.problem.id)
      // Store drill ID for result submission
      sessionStorage.setItem(`drill_${session.session_token}`, String(drill.id))
      navigate(`/assessment/${session.session_token}`)
    } catch (e) {
      setError(e instanceof Error ? e.message : 'Failed to start drill')
      setStarting(null)
    }
  }

  if (loading) {
    return (
      <>
        <Header />
        <div className="empty-state">Loading drills...</div>
      </>
    )
  }

  return (
    <>
      <Header />
      <div className="container">
        <h2 style={{ marginBottom: 24 }}>Your Drills</h2>

        {error && (
          <div style={{ padding: 16, background: '#7f1d1d', borderRadius: 8, marginBottom: 20 }}>
            {error}
          </div>
        )}

        {drills.length === 0 ? (
          <div className="empty-state">
            <h3>No drills assigned</h3>
            <p>Complete an assessment to receive targeted drills based on your performance.</p>
          </div>
        ) : (
          <div className="drill-list">
            {drills.map((drill) => (
              <div key={drill.id} className={`drill-item ${drill.completed ? 'completed' : ''}`}>
                <div>
                  <h3 style={{ marginBottom: 8 }}>{drill.problem.title}</h3>
                  <div style={{ display: 'flex', gap: 16, fontSize: 14, color: '#9ca3af' }}>
                    <span className={`classification-badge ${drill.target_category}`} style={{ fontSize: 10, padding: '2px 6px' }}>
                      {drill.target_category.replace('_', ' ')}
                    </span>
                    <span>⏱️ {Math.floor(drill.problem.time_limit_sec / 60)} min</span>
                    <span>Assigned: {new Date(drill.assigned_at).toLocaleDateString()}</span>
                  </div>
                </div>
                <div style={{ display: 'flex', alignItems: 'center', gap: 12 }}>
                  {drill.completed ? (
                    <span style={{ color: '#10b981', fontWeight: 600 }}>✓ Completed</span>
                  ) : (
                    <button
                      className="btn btn-primary"
                      onClick={() => handleStart(drill)}
                      disabled={starting === drill.id}
                    >
                      {starting === drill.id ? 'Starting...' : 'Start Drill'}
                    </button>
                  )}
                </div>
              </div>
            ))}
          </div>
        )}
      </div>
    </>
  )
}

