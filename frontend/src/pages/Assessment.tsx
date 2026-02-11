import { useState, useEffect, useCallback } from 'react'
import { useParams, useNavigate } from 'react-router-dom'
import { CodeEditor } from '@/components/CodeEditor'
import { Timer } from '@/components/Timer'
import { ProblemPane } from '@/components/ProblemPane'
import { useTelemetry } from '@/hooks/useTelemetry'
import { useTimer } from '@/hooks/useTimer'
import { api } from '@/api/client'
import type { Problem } from '@/types'

export function Assessment() {
  const { sessionToken } = useParams<{ sessionToken: string }>()
  const navigate = useNavigate()

  const [problem, setProblem] = useState<Problem | null>(null)
  const [code, setCode] = useState('')
  const [timeLimit, setTimeLimit] = useState(900)
  const [loading, setLoading] = useState(true)
  const [submitting, setSubmitting] = useState(false)
  const [error, setError] = useState<string | null>(null)
  const [isExpired, setIsExpired] = useState(false)

  const telemetry = useTelemetry()

  const handleExpire = useCallback(() => {
    setIsExpired(true)
    handleSubmit()
  }, [])

  const timer = useTimer({
    durationSec: timeLimit,
    onExpire: handleExpire,
  })

  useEffect(() => {
    if (!sessionToken) return

    // Fetch session info to get problem ID
    fetch(`/api/v1/sessions/${sessionToken}`, { credentials: 'include' })
      .then(res => res.json())
      .then(async (session) => {
        const prob = await api.getProblem(session.problem_id)
        setProblem(prob)
        setCode(prob.starter_code)
        setTimeLimit(prob.time_limit_sec)
        timer.reset(prob.time_limit_sec)
        timer.start()
        telemetry.reset()
        setLoading(false)
      })
      .catch(() => {
        setError('Failed to load session')
        setLoading(false)
      })
  }, [sessionToken])

  const handleSubmit = async () => {
    if (!sessionToken || submitting) return

    setSubmitting(true)
    timer.stop()

    try {
      const events = telemetry.getEvents()
      await api.submit(sessionToken, code, events)
      navigate(`/results/${sessionToken}`)
    } catch (e) {
      setError(e instanceof Error ? e.message : 'Submission failed')
      setSubmitting(false)
    }
  }

  if (loading) {
    return (
      <div className="empty-state">
        <h3>Loading assessment...</h3>
      </div>
    )
  }

  if (error || !problem) {
    return (
      <div className="container">
        <div style={{ padding: 16, background: '#7f1d1d', borderRadius: 8 }}>
          {error || 'Failed to load problem'}
        </div>
      </div>
    )
  }

  return (
    <div style={{ height: '100vh', display: 'flex', flexDirection: 'column' }}>
      <div className="header">
        <h1 style={{ fontSize: 18 }}>{problem.title}</h1>
        <div style={{ display: 'flex', alignItems: 'center', gap: 16 }}>
          <Timer
            formattedTime={timer.formattedTime}
            remainingSec={timer.remainingSec}
            totalSec={timeLimit}
          />
          <button
            className="btn btn-success"
            onClick={handleSubmit}
            disabled={submitting || isExpired}
          >
            {submitting ? 'Submitting...' : 'Submit'}
          </button>
        </div>
      </div>

      <div className="assessment-layout">
        <ProblemPane
          title={problem.title}
          description={problem.description}
          difficulty={problem.difficulty}
        />

        <div className="editor-pane">
          <CodeEditor
            value={code}
            onChange={setCode}
            onKeyDown={telemetry.recordKeystroke}
            onCursorChange={telemetry.recordCursorMove}
            onContentChange={telemetry.recordEdit}
            onSyntaxChange={telemetry.recordSyntaxCheck}
            disabled={isExpired || submitting}
          />
        </div>
      </div>
    </div>
  )
}


