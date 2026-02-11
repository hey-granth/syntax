// Typing Fluency Types

export interface Language {
  language: string
  display_name: string
  snippet_count: number
  complexity_range: [number, number]
}

export interface Snippet {
  id: number
  content: string
  complexity: number
  char_count: number
  line_count: number
}

export interface TypingSessionConfig {
  language: string
  duration_minutes: number
}

export interface TypingSession {
  session_token: string
  session_id: number
  language: string
  duration_seconds: number
  first_snippet: Snippet
}

export interface TelemetryEventData {
  event_type: string
  timestamp_ms: number
  character_typed?: string
  is_correct?: boolean
  is_backspace?: boolean
  pause_duration_ms?: number
  symbol_type?: string
  payload?: Record<string, any>
}

export interface TypingMetrics {
  speed: {
    characters_per_minute: number
    words_per_minute: number
    wpm_over_time: Array<{ timestamp: number; wpm: number }>
  }
  accuracy: {
    raw_percent: number
    adjusted_percent: number
    accuracy_over_time: Array<{ timestamp: number; accuracy: number }>
    total_characters: number
    correct_characters: number
    error_characters: number
  }
  errors: {
    backspace_count: number
    backspace_density: number
    error_rate_by_symbol: Record<string, number>
    recovery_efficiency: number
  }
  timing: {
    total_pauses: number
    average_pause_ms: number
    max_pause_ms: number
    symbol_hesitation: Record<string, number>
  }
  symbol_mastery: {
    accuracy_by_category: Record<string, number>
  }
}

export interface SessionReport {
  session: {
    id: number
    language: string
    target_duration_sec: number
    actual_duration_sec: number
    started_at: string
    submitted_at: string
    complexity_progression: {
      starting: number
      ending: number
    }
  }
  metrics: TypingMetrics
  insights: {
    strengths: string[]
    weaknesses: string[]
    recommendations: string[]
  }
}

export interface TypingHistorySession {
  session_id: number
  session_token: string
  language: string
  duration_sec: number
  started_at: string
  complexity_range: [number, number]
  metrics?: {
    wpm: number
    accuracy: number
    backspace_density: number
  }
}

export interface UserTypingStats {
  total_sessions: number
  languages_practiced: string[]
  overall_stats: {
    average_wpm: number
    average_accuracy: number
  } | null
  by_language: Record<string, {
    sessions: number
    avg_wpm: number
    avg_accuracy: number
    best_wpm: number
  }>
}

// Legacy types (kept for backward compatibility)

export interface Problem {
  id: number
  slug: string
  title: string
  description: string
  starter_code: string
  time_limit_sec: number
  difficulty: string
}

export interface ProblemListItem {
  id: number
  slug: string
  title: string
  difficulty: string
  time_limit_sec: number
}

export interface SessionResponse {
  session_token: string
  problem_id: number
  started_at: string
  time_limit_sec: number
  is_anonymous: boolean
}

export interface TelemetryEvent {
  event_type: 'keystroke' | 'cursor_move' | 'edit' | 'syntax_check'
  timestamp_ms: number
  payload: Record<string, unknown>
}

export interface User {
  id: number
  email: string
}

export interface Token {
  access_token: string
  token_type: string
}



