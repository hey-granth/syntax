interface ProblemPaneProps {
  title: string
  description: string
  difficulty: string
}

export function ProblemPane({ title, description, difficulty }: ProblemPaneProps) {
  return (
    <div className="problem-pane">
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 16 }}>
        <h2>{title}</h2>
        <span
          style={{
            padding: '4px 8px',
            borderRadius: 4,
            fontSize: 12,
            fontWeight: 600,
            textTransform: 'uppercase',
            background: difficulty === 'easy' ? '#10b981' : difficulty === 'medium' ? '#f59e0b' : '#ef4444',
            color: difficulty === 'medium' ? 'black' : 'white',
          }}
        >
          {difficulty}
        </span>
      </div>
      <div style={{ whiteSpace: 'pre-wrap', lineHeight: 1.6 }}>
        {description.split('\n').map((line, i) => {
          if (line.startsWith('**') && line.endsWith('**')) {
            return <strong key={i} style={{ display: 'block', marginTop: 16, marginBottom: 8 }}>{line.slice(2, -2)}</strong>
          }
          if (line.startsWith('Input:') || line.startsWith('Output:')) {
            return <div key={i} style={{ fontFamily: 'monospace', background: '#1f2937', padding: 8, borderRadius: 4, marginBottom: 8 }}>{line}</div>
          }
          return <div key={i}>{line}</div>
        })}
      </div>
    </div>
  )
}

