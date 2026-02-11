import { useCallback, useRef } from 'react'
import type { TelemetryEvent } from '@/types'

export function useTelemetry() {
  const eventsRef = useRef<TelemetryEvent[]>([])
  const startTimeRef = useRef<number>(Date.now())

  const reset = useCallback(() => {
    eventsRef.current = []
    startTimeRef.current = Date.now()
  }, [])

  const getTimestamp = useCallback(() => {
    return Date.now() - startTimeRef.current
  }, [])

  const recordKeystroke = useCallback((key: string, code: string) => {
    eventsRef.current.push({
      event_type: 'keystroke',
      timestamp_ms: getTimestamp(),
      payload: { key, code },
    })
  }, [getTimestamp])

  const recordCursorMove = useCallback((line: number, column: number) => {
    eventsRef.current.push({
      event_type: 'cursor_move',
      timestamp_ms: getTimestamp(),
      payload: { line, column },
    })
  }, [getTimestamp])

  const recordEdit = useCallback((
    text: string,
    removedLength: number,
    startLine: number,
    startColumn: number
  ) => {
    eventsRef.current.push({
      event_type: 'edit',
      timestamp_ms: getTimestamp(),
      payload: {
        text,
        removed_length: removedLength,
        start_line: startLine,
        start_column: startColumn,
      },
    })
  }, [getTimestamp])

  const recordSyntaxCheck = useCallback((valid: boolean, errors: string[]) => {
    eventsRef.current.push({
      event_type: 'syntax_check',
      timestamp_ms: getTimestamp(),
      payload: { valid, errors },
    })
  }, [getTimestamp])

  const getEvents = useCallback((): TelemetryEvent[] => {
    return [...eventsRef.current]
  }, [])

  return {
    reset,
    recordKeystroke,
    recordCursorMove,
    recordEdit,
    recordSyntaxCheck,
    getEvents,
  }
}

