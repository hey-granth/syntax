import { useState, useEffect } from 'react'
import { useParams, Link } from 'react-router-dom'
import { Header } from '@/components/Header'
import { api } from '@/api/client'
import type { DiagnosticSummary } from '@/types'

export function Results() {
  const { sessionToken } = useParams<{ sessionToken: string }>()
  const [data, setData] = useState<DiagnosticSummary | null>(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState<string | null>(null)

  useEffect(() => {
    if (!sessionToken) return

    api.getMetrics(sessionToken)
      .then(setData)
      .catch((e) => setError(e.message))
      .finally(() => setLoading(false))
  }, [sessionToken])

  if (loading) {
    return (
      <>
        <Header />
        <div className="empty-state">Loading results...</div>
      </>
    )
  }

  if (error || !data) {
    return (
      <>
        <Header />
        <div className="container">
          <div style={{ padding: 16, background: '#7f1d1d', borderRadius: 8 }}>
            {error || 'Failed to load results'}
          </div>
        </div>
      </>
    )
  }

  const { metrics, classification } = data

  const formatMs = (ms: number) => {
    if (ms < 1000) return `${ms}ms`
    if (ms < 60000) return `${(ms / 1000).toFixed(1)}s`
    return `${(ms / 60000).toFixed(1)}m`
  }

  const getMetricClass = (value: number, thresholds: { good: number; warning: number }, invert = false) => {
    if (invert) {
      if (value >= thresholds.good) return 'success'
      if (value >= thresholds.warning) return 'warning'
      return 'danger'
    }
    if (value <= thresholds.good) return 'success'
    if (value <= thresholds.warning) return 'warning'
    return 'danger'
  }

  return (
    <>
      <Header />
      <div className="container">
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 24 }}>
          <h2>Assessment Results</h2>
          <span className={`classification-badge ${classification.category}`}>
            {classification.category === 'none' ? 'Completed Successfully' : classification.category.replace('_', ' ')}
          </span>
        </div>

        <div className="card">
          <h3 style={{ marginBottom: 16 }}>Execution Metrics</h3>
          <div className="metrics-grid">
            <div className="metric-card">
              <div className="label">Completion</div>
              <div className={`value ${metrics.completed ? 'success' : 'danger'}`}>
                {metrics.completed ? '✓ Passed' : '✗ Failed'}
              </div>
            </div>

            <div className="metric-card">
              <div className="label">Test Pass Rate</div>
              <div className={`value ${getMetricClass(metrics.test_pass_ratio, { good: 1, warning: 0.5 }, true)}`}>
                {(metrics.test_pass_ratio * 100).toFixed(0)}%
              </div>
            </div>

            <div className="metric-card">
              <div className="label">Total Time</div>
              <div className="value">{formatMs(metrics.total_time_ms)}</div>
            </div>

            <div className="metric-card">
              <div className="label">Time to First Valid Code</div>
              <div className="value">{formatMs(metrics.time_to_first_valid_ms)}</div>
            </div>

            <div className="metric-card">
              <div className="label">Edit Churn Ratio</div>
              <div className={`value ${getMetricClass(metrics.edit_churn_ratio, { good: 0.3, warning: 0.5 })}`}>
                {metrics.edit_churn_ratio.toFixed(2)}
              </div>
            </div>

            <div className="metric-card">
              <div className="label">Backspace Density</div>
              <div className={`value ${getMetricClass(metrics.backspace_density, { good: 0.1, warning: 0.15 })}`}>
                {(metrics.backspace_density * 100).toFixed(1)}%
              </div>
            </div>

            <div className="metric-card">
              <div className="label">Cursor Travel</div>
              <div className="value">{metrics.cursor_travel_distance}</div>
            </div>

            <div className="metric-card">
              <div className="label">Invalid Syntax Time</div>
              <div className={`value ${getMetricClass(metrics.invalid_syntax_time_ms / Math.max(metrics.total_time_ms, 1), { good: 0.1, warning: 0.2 })}`}>
                {formatMs(metrics.invalid_syntax_time_ms)}
              </div>
            </div>
          </div>
        </div>

        {classification.category !== 'none' && (
          <div className="card">
            <h3 style={{ marginBottom: 16 }}>Failure Analysis</h3>
            <p style={{ marginBottom: 16, color: '#9ca3af' }}>
              {classification.category === 'execution_friction' &&
                'Your session showed signs of execution friction: high correction rates and time spent in invalid syntax states. Focus on typing fluency and syntax familiarity.'}
              {classification.category === 'cognitive_deadend' &&
                'Your session showed signs of cognitive deadlock: excessive navigation and variable typing patterns. Focus on problem decomposition before coding.'}
              {classification.category === 'mixed' &&
                'Your session showed mixed signals of both execution friction and cognitive challenges. Consider both syntax practice and decomposition exercises.'}
            </p>
            <p style={{ fontSize: 14, color: '#6b7280' }}>
              Confidence: {(classification.confidence * 100).toFixed(0)}%
            </p>
          </div>
        )}

        {data.drill_assigned && (
          <div className="card" style={{ background: '#1e3a5f' }}>
            <h3 style={{ marginBottom: 8 }}>📝 Drill Assigned</h3>
            <p style={{ marginBottom: 16, color: '#9ca3af' }}>
              Based on your session analysis, a targeted drill has been assigned to help improve your execution patterns.
            </p>
            <Link to="/drills" className="btn btn-primary">View Drills</Link>
          </div>
        )}

        <div style={{ marginTop: 24 }}>
          <Link to="/" className="btn btn-secondary">Back to Problems</Link>
        </div>
      </div>
    </>
  )
}

