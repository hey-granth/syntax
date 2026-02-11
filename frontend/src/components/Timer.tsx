interface TimerProps {
  formattedTime: string
  remainingSec: number
  totalSec: number
}

export function Timer({ formattedTime, remainingSec, totalSec }: TimerProps) {
  const ratio = remainingSec / totalSec

  let color = '#3b82f6' // blue
  let bgColor = 'rgba(59, 130, 246, 0.1)'

  if (ratio < 0.1) {
    color = '#ef4444' // red
    bgColor = 'rgba(239, 68, 68, 0.1)'
  } else if (ratio < 0.25) {
    color = '#f59e0b' // orange
    bgColor = 'rgba(245, 158, 11, 0.1)'
  }

  return (
    <div style={{
      display: 'flex',
      alignItems: 'center',
      gap: 12,
      padding: '10px 20px',
      background: bgColor,
      borderRadius: 8,
      border: `2px solid ${color}20`
    }}>
      <div style={{
        width: 8,
        height: 8,
        borderRadius: '50%',
        background: color,
        animation: ratio < 0.25 ? 'pulse 1s infinite' : 'none'
      }} />
      <div style={{
        fontSize: 18,
        fontWeight: 700,
        fontFamily: 'monospace',
        color: color
      }}>
        {formattedTime}
      </div>
    </div>
  )
}

