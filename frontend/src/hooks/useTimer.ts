import { useState, useEffect, useCallback, useRef } from 'react'

interface UseTimerOptions {
  durationSec: number
  onExpire: () => void
}

export function useTimer({ durationSec, onExpire }: UseTimerOptions) {
  const [remainingSec, setRemainingSec] = useState(durationSec)
  const [isRunning, setIsRunning] = useState(false)
  const expireCallbackRef = useRef(onExpire)

  // Keep callback ref updated
  expireCallbackRef.current = onExpire

  useEffect(() => {
    if (!isRunning) return

    const interval = setInterval(() => {
      setRemainingSec((prev) => {
        if (prev <= 1) {
          setIsRunning(false)
          expireCallbackRef.current()
          return 0
        }
        return prev - 1
      })
    }, 1000)

    return () => clearInterval(interval)
  }, [isRunning])

  const start = useCallback(() => {
    setIsRunning(true)
  }, [])

  const stop = useCallback(() => {
    setIsRunning(false)
  }, [])

  const reset = useCallback((newDuration?: number) => {
    setRemainingSec(newDuration ?? durationSec)
    setIsRunning(false)
  }, [durationSec])

  const formatTime = (seconds: number): string => {
    const mins = Math.floor(seconds / 60)
    const secs = seconds % 60
    return `${mins.toString().padStart(2, '0')}:${secs.toString().padStart(2, '0')}`
  }

  return {
    remainingSec,
    formattedTime: formatTime(remainingSec),
    isRunning,
    isExpired: remainingSec === 0,
    start,
    stop,
    reset,
  }
}

