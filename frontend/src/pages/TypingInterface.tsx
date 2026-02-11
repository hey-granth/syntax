import { useState, useEffect, useCallback, useRef } from 'react'
import { useParams, useNavigate } from 'react-router-dom'
import { motion } from 'framer-motion'
import { Timer } from '@/components/Timer'
import { useTimer } from '@/hooks/useTimer'
import { api } from '@/api/client'
import type { Snippet, TelemetryEventData } from '@/types'

export function TypingInterface() {
  const { sessionToken } = useParams<{ sessionToken: string }>()
  const navigate = useNavigate()

  const [currentSnippet, setCurrentSnippet] = useState<Snippet | null>(null)
  const [userInput, setUserInput] = useState('')
  const [cursorPosition, setCursorPosition] = useState(0)
  const [sessionDuration, setSessionDuration] = useState(600)
  const [language, setLanguage] = useState('')
  const [sessionStartTime] = useState(Date.now())

  const [telemetryEvents, setTelemetryEvents] = useState<TelemetryEventData[]>([])
  const [snippetCompletions, setSnippetCompletions] = useState<any[]>([])
  const [currentSnippetStartTime, setCurrentSnippetStartTime] = useState(Date.now())
  const [snippetSequence, setSnippetSequence] = useState(0)

  const [loading, setLoading] = useState(true)
  const [submitting, setSubmitting] = useState(false)
  const [isExpired, setIsExpired] = useState(false)

  const lastKeypressTime = useRef(Date.now())
  const inputRef = useRef<HTMLTextAreaElement>(null)

  const handleExpire = useCallback(async () => {
    setIsExpired(true)
    await handleSubmit()
  }, [sessionToken])

  const timer = useTimer({
    durationSec: sessionDuration,
    onExpire: handleExpire,
  })

  // Initialize session - session is already created, just fetch the first snippet
  useEffect(() => {
    if (!sessionToken) return

    // The session was already created on the home page
    // We just need to get the session status and first snippet
    // For now, we'll use the session token directly
    // In a production system, you'd fetch session details by token

    // Placeholder: This should be replaced with a proper session fetch
    // For now, start a new session (this is a workaround)
    api.startTypingSession({ language: 'python', duration_minutes: 10 })
      .then(session => {
        setCurrentSnippet(session.first_snippet)
        setLanguage(session.language)
        setSessionDuration(session.duration_seconds)
        timer.reset(session.duration_seconds)
        timer.start()
        setLoading(false)
        setCurrentSnippetStartTime(Date.now())
      })
      .catch((err) => {
        console.error('Failed to initialize session:', err)
        setLoading(false)
      })
  }, [sessionToken])

  // Focus input on mount
  useEffect(() => {
    inputRef.current?.focus()
  }, [])

  const recordTelemetry = useCallback((event: TelemetryEventData) => {
    setTelemetryEvents(prev => [...prev, event])
  }, [])

  const handleKeyDown = useCallback((e: React.KeyboardEvent<HTMLTextAreaElement>) => {
    if (isExpired || !currentSnippet) return

    const now = Date.now()
    const pauseDuration = now - lastKeypressTime.current
    lastKeypressTime.current = now

    const timestampMs = now - sessionStartTime

    if (e.key === 'Backspace') {
      recordTelemetry({
        event_type: 'keystroke',
        timestamp_ms: timestampMs,
        is_backspace: true,
        pause_duration_ms: pauseDuration,
        payload: {},
      })
      return
    }

    if (e.key.length === 1) {
      const expectedChar = currentSnippet.content[cursorPosition]
      const isCorrect = e.key === expectedChar
      const symbolType = categorizeSymbol(e.key)

      recordTelemetry({
        event_type: 'keystroke',
        timestamp_ms: timestampMs,
        character_typed: e.key,
        is_correct: isCorrect,
        is_backspace: false,
        pause_duration_ms: pauseDuration > 100 ? pauseDuration : undefined,
        symbol_type: symbolType,
        payload: { expected: expectedChar },
      })
    }
  }, [cursorPosition, currentSnippet, isExpired, sessionStartTime, recordTelemetry])

  const handleInputChange = useCallback((e: React.ChangeEvent<HTMLTextAreaElement>) => {
    if (isExpired || !currentSnippet) return

    const newInput = e.target.value
    setUserInput(newInput)
    setCursorPosition(newInput.length)

    // Check if snippet is completed
    if (newInput === currentSnippet.content) {
      handleSnippetComplete()
    }
  }, [currentSnippet, isExpired])

  const handleSnippetComplete = useCallback(async () => {
    if (!currentSnippet || !sessionToken) return

    const completionTime = Date.now()

    // Record snippet completion
    const errors = telemetryEvents.filter(e => e.is_correct === false).length

    setSnippetCompletions(prev => [...prev, {
      snippet_id: currentSnippet.id,
      sequence_order: snippetSequence,
      completed_at_ms: completionTime - sessionStartTime,
      char_count_typed: userInput.length,
      error_count: errors,
    }])

    // Calculate recent performance for next snippet
    const recentWpm = calculateRecentWpm()
    const recentAccuracy = calculateRecentAccuracy()

    try {
      const { snippet } = await api.getNextSnippet(sessionToken, recentWpm, recentAccuracy)
      setCurrentSnippet(snippet)
      setUserInput('')
      setCursorPosition(0)
      setCurrentSnippetStartTime(Date.now())
      setSnippetSequence(prev => prev + 1)
      inputRef.current?.focus()
    } catch (e) {
      console.error('Failed to get next snippet:', e)
    }
  }, [currentSnippet, sessionToken, telemetryEvents, userInput, snippetSequence, sessionStartTime, currentSnippetStartTime])

  const calculateRecentWpm = (): number => {
    const recentEvents = telemetryEvents.slice(-100)
    const chars = recentEvents.filter(e => e.event_type === 'keystroke' && !e.is_backspace).length
    const timeMinutes = 1 // Approximate
    return (chars / 5) / timeMinutes
  }

  const calculateRecentAccuracy = (): number => {
    const recentEvents = telemetryEvents.slice(-100)
    const typedChars = recentEvents.filter(e => e.event_type === 'keystroke' && !e.is_backspace)
    if (typedChars.length === 0) return 1.0
    const correct = typedChars.filter(e => e.is_correct).length
    return correct / typedChars.length
  }

  const handleSubmit = async () => {
    if (!sessionToken || submitting) return

    setSubmitting(true)
    timer.stop()

    try {
      await api.submitTypingSession(sessionToken, telemetryEvents, snippetCompletions)
      navigate(`/report/${sessionToken}`)
    } catch (e) {
      console.error('Submission failed:', e)
      setSubmitting(false)
    }
  }

  if (loading) {
    return <div className="empty-state">Loading session...</div>
  }

  if (!currentSnippet) {
    return <div className="empty-state">No snippet available</div>
  }

  const snippetChars = currentSnippet.content.split('')
  const userChars = userInput.split('')

  return (
    <div style={{ height: '100vh', display: 'flex', flexDirection: 'column', background: '#0f172a' }}>
      {/* Header */}
      <div className="header" style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', padding: '16px 24px', borderBottom: '1px solid #1e293b' }}>
        <div>
          <span style={{ fontSize: 14, color: '#94a3b8', marginRight: 16 }}>
            {language.toUpperCase()}
          </span>
          <span style={{ fontSize: 14, color: '#94a3b8' }}>
            Complexity: {currentSnippet.complexity}/10
          </span>
        </div>
        <div style={{ display: 'flex', alignItems: 'center', gap: 16 }}>
          <Timer
            formattedTime={timer.formattedTime}
            remainingSec={timer.remainingSec}
            totalSec={sessionDuration}
          />
          <button
            className="btn btn-success"
            onClick={handleSubmit}
            disabled={submitting || isExpired}
            style={{ padding: '8px 20px' }}
          >
            {submitting ? 'Submitting...' : 'Finish'}
          </button>
        </div>
      </div>

      {/* Main Content */}
      <div style={{ flex: 1, display: 'flex', flexDirection: 'column', padding: 40, alignItems: 'center', justifyContent: 'center', overflow: 'auto' }}>
        {/* Snippet Display */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          style={{
            marginBottom: 32,
            padding: 24,
            background: '#1e293b',
            borderRadius: 8,
            fontFamily: 'monospace',
            fontSize: 18,
            lineHeight: 1.8,
            whiteSpace: 'pre',
            maxWidth: 800,
            width: '100%',
          }}
        >
          {snippetChars.map((char, i) => {
            let color = '#64748b' // default gray
            if (i < userChars.length) {
              color = userChars[i] === char ? '#10b981' : '#ef4444' // green or red
            } else if (i === userChars.length) {
              color = '#3b82f6' // current cursor - blue
            }

            return (
              <span key={i} style={{ color, background: i === userChars.length ? 'rgba(59, 130, 246, 0.2)' : 'transparent' }}>
                {char}
              </span>
            )
          })}
        </motion.div>

        {/* Hidden Input (captures keystrokes) */}
        <textarea
          ref={inputRef}
          value={userInput}
          onChange={handleInputChange}
          onKeyDown={handleKeyDown}
          disabled={isExpired || submitting}
          style={{
            position: 'absolute',
            opacity: 0,
            pointerEvents: 'none',
            height: 0,
          }}
          autoFocus
        />

        {/* Stats */}
        <div style={{ display: 'flex', gap: 24, color: '#94a3b8', fontSize: 14 }}>
          <div>
            Progress: {userInput.length}/{currentSnippet.char_count}
          </div>
          <div>
            Snippets: {snippetSequence + 1}
          </div>
        </div>
      </div>

      {/* Instructions */}
      <div style={{ padding: 16, textAlign: 'center', color: '#64748b', fontSize: 14, borderTop: '1px solid #1e293b' }}>
        Type the code exactly as shown. Press Backspace to correct errors.
      </div>
    </div>
  )
}

function categorizeSymbol(char: string): string {
  const categories: Record<string, string[]> = {
    'brackets': ['(', ')', '[', ']', '{', '}'],
    'operators': ['+', '-', '*', '/', '%', '=', '<', '>', '!', '&', '|', '^', '~'],
    'delimiters': [',', '.', ';', ':'],
    'quotes': ['"', "'", '`'],
    'special': ['@', '#', '$', '\\', '_'],
  }

  for (const [category, chars] of Object.entries(categories)) {
    if (chars.includes(char)) return category
  }

  if (char.match(/[a-zA-Z]/)) return 'alpha'
  if (char.match(/[0-9]/)) return 'digit'
  if (char.match(/\s/)) return 'whitespace'

  return 'other'
}

