import { useAuthStore } from '@/store/auth'
import type {
  Problem,
  ProblemListItem,
  SessionResponse,
  TelemetryEvent,
  SubmissionResponse,
  DiagnosticSummary,
  DrillAssignment,
  Token, Language,
  TypingSession,
  TypingSessionConfig,
  Snippet,
  TelemetryEventData,
  SessionReport,
  TypingHistorySession,
  UserTypingStats,
} from '@/types'

const API_BASE = '/api/v1'

async function request<T>(
  path: string,
  options: RequestInit = {}
): Promise<T> {
  const token = useAuthStore.getState().token

  const headers: Record<string, string> = {
    'Content-Type': 'application/json',
    ...options.headers as Record<string, string>,
  }

  if (token) {
    headers['Authorization'] = `Bearer ${token}`
  }

  const response = await fetch(`${API_BASE}${path}`, {
    ...options,
    headers,
    credentials: 'include',
  })

  if (!response.ok) {
    const error = await response.json().catch(() => ({ detail: 'Request failed' }))
    throw new Error(error.detail || 'Request failed')
  }

  return response.json()
}

export const api = {
  // Auth
  async register(email: string, password: string): Promise<void> {
    await request('/auth/register', {
      method: 'POST',
      body: JSON.stringify({ email, password }),
    })
  },

  async login(email: string, password: string): Promise<Token> {
    const formData = new URLSearchParams()
    formData.append('username', email)
    formData.append('password', password)

    const response = await fetch(`${API_BASE}/auth/login`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
      body: formData,
      credentials: 'include',
    })

    if (!response.ok) {
      const error = await response.json().catch(() => ({ detail: 'Login failed' }))
      throw new Error(error.detail || 'Login failed')
    }

    return response.json()
  },

  // Problems
  async listProblems(): Promise<ProblemListItem[]> {
    return request('/problems')
  },

  async getProblem(id: number): Promise<Problem> {
    return request(`/problems/${id}`)
  },

  // Sessions
  async createSession(problemId: number): Promise<SessionResponse> {
    return request('/sessions', {
      method: 'POST',
      body: JSON.stringify({ problem_id: problemId }),
    })
  },

  // Telemetry
  async sendTelemetry(sessionToken: string, events: TelemetryEvent[]): Promise<void> {
    await request('/telemetry', {
      method: 'POST',
      body: JSON.stringify({ session_token: sessionToken, events }),
    })
  },

  // Submissions
  async submit(
    sessionToken: string,
    code: string,
    events: TelemetryEvent[]
  ): Promise<SubmissionResponse> {
    return request('/submit', {
      method: 'POST',
      body: JSON.stringify({
        session_token: sessionToken,
        code,
        events: events.map(e => ({
          event_type: e.event_type,
          timestamp_ms: e.timestamp_ms,
          payload: e.payload,
        })),
      }),
    })
  },

  // Metrics
  async getMetrics(sessionToken: string): Promise<DiagnosticSummary> {
    return request(`/metrics/${sessionToken}`)
  },

  // Drills
  async getDrills(): Promise<DrillAssignment[]> {
    return request('/drills')
  },

  async submitDrillResult(drillId: number, sessionToken: string): Promise<void> {
    await request(`/drills/${drillId}/result`, {
      method: 'POST',
      body: JSON.stringify({ session_token: sessionToken }),
    })
  },

  // Typing Fluency Platform
  async getLanguages(): Promise<{ languages: Language[]; available_durations: number[] }> {
    return request('/languages')
  },

  async startTypingSession(config: TypingSessionConfig): Promise<TypingSession> {
    return request('/typing-session/start', {
      method: 'POST',
      body: JSON.stringify({
        language: config.language,
        duration_minutes: config.duration_minutes,
      }),
    })
  },

  async getNextSnippet(
    sessionToken: string,
    recentWpm: number,
    recentAccuracy: number
  ): Promise<{ snippet: Snippet }> {
    return request('/typing-session/next-snippet', {
      method: 'POST',
      body: JSON.stringify({
        session_token: sessionToken,
        recent_wpm: recentWpm,
        recent_accuracy: recentAccuracy,
      }),
    })
  },

  async submitTypingSession(
    sessionToken: string,
    telemetryEvents: TelemetryEventData[],
    snippetCompletions: any[]
  ): Promise<{ session_id: number; report_available: boolean; metrics_computed: boolean }> {
    return request('/typing-session/submit', {
      method: 'POST',
      body: JSON.stringify({
        session_token: sessionToken,
        telemetry_events: telemetryEvents,
        snippet_completions: snippetCompletions,
      }),
    })
  },

  async getTypingReport(sessionToken: string): Promise<SessionReport> {
    return request(`/typing-session/${sessionToken}/report`)
  },

  async getTypingHistory(limit: number = 20): Promise<{ sessions: TypingHistorySession[]; total: number }> {
    return request(`/user/typing-history?limit=${limit}`)
  },

  async getTypingStats(): Promise<UserTypingStats> {
    return request('/user/typing-stats')
  },
}

