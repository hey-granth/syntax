import { useState, useEffect } from 'react'
import { useParams, useNavigate } from 'react-router-dom'
import { motion } from 'framer-motion'
import { LineChart, Line, BarChart, Bar, RadarChart, PolarGrid, PolarAngleAxis, PolarRadiusAxis, Radar, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer } from 'recharts'
import { Header } from '@/components/Header'
import { api } from '@/api/client'
import type { SessionReport } from '@/types'

export function TypingReport() {
  const { sessionToken } = useParams<{ sessionToken: string }>()
  const navigate = useNavigate()
  const [report, setReport] = useState<SessionReport | null>(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState<string | null>(null)

  useEffect(() => {
    if (!sessionToken) return

    api.getTypingReport(sessionToken)
      .then(setReport)
      .catch(e => setError(e.message))
      .finally(() => setLoading(false))
  }, [sessionToken])

  if (loading) {
    return (
      <>
        <Header />
        <div className="empty-state">Computing metrics...</div>
      </>
    )
  }

  if (error || !report) {
    return (
      <>
        <Header />
        <div className="container">
          <div style={{ padding: 16, background: '#7f1d1d', borderRadius: 8 }}>
            {error || 'Report not available'}
          </div>
        </div>
      </>
    )
  }

  const { session, metrics, insights } = report

  // Prepare radar chart data
  const radarData = [
    { skill: 'Speed', value: Math.min(100, (metrics.speed.words_per_minute / 60) * 100) },
    { skill: 'Accuracy', value: metrics.accuracy.adjusted_percent },
    { skill: 'Consistency', value: Math.max(0, 100 - (metrics.errors.backspace_density * 100)) },
    { skill: 'Recovery', value: Math.max(0, 100 - (metrics.errors.recovery_efficiency - 1) * 50) },
  ]

  // Prepare error distribution data
  const errorData = Object.entries(metrics.errors.error_rate_by_symbol || {}).map(([symbol, rate]) => ({
    symbol: symbol,
    errorRate: (rate * 100).toFixed(1),
  }))

  // Prepare symbol accuracy data
  const symbolAccuracyData = Object.entries(metrics.symbol_mastery.accuracy_by_category || {}).map(([category, accuracy]) => ({
    category: category,
    accuracy: Number(accuracy),
  }))

  return (
    <>
      <Header />
      <div className="container" style={{ maxWidth: 1200, margin: '0 auto', padding: '40px 20px' }}>
        {/* Header */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          style={{ marginBottom: 40 }}
        >
          <h1 style={{ fontSize: 32, fontWeight: 700, marginBottom: 8 }}>Session Report</h1>
          <div style={{ fontSize: 14, color: '#9ca3af' }}>
            {session.language.toUpperCase()} • {Math.floor(session.actual_duration_sec / 60)} minutes •
            Complexity {session.complexity_progression.starting}→{session.complexity_progression.ending}
          </div>
        </motion.div>

        {/* Key Metrics Cards */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.1 }}
          style={{
            display: 'grid',
            gridTemplateColumns: 'repeat(auto-fit, minmax(200px, 1fr))',
            gap: 16,
            marginBottom: 40,
          }}
        >
          <MetricCard
            label="Words Per Minute"
            value={metrics.speed.words_per_minute.toFixed(1)}
            subtext="Average typing speed"
          />
          <MetricCard
            label="Accuracy"
            value={`${metrics.accuracy.adjusted_percent.toFixed(1)}%`}
            subtext={`${metrics.accuracy.correct_characters}/${metrics.accuracy.total_characters} correct`}
          />
          <MetricCard
            label="Backspaces"
            value={metrics.errors.backspace_count.toString()}
            subtext={`${(metrics.errors.backspace_density * 100).toFixed(1)}% density`}
          />
          <MetricCard
            label="Avg Pause"
            value={`${metrics.timing.average_pause_ms.toFixed(0)}ms`}
            subtext={`${metrics.timing.total_pauses} total pauses`}
          />
        </motion.div>

        {/* Charts Row 1: Speed and Accuracy Over Time */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.2 }}
          style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 24, marginBottom: 40 }}
        >
          <ChartCard title="Speed Over Time">
            <ResponsiveContainer width="100%" height={250}>
              <LineChart data={metrics.speed.wpm_over_time}>
                <CartesianGrid strokeDasharray="3 3" stroke="#374151" />
                <XAxis dataKey="timestamp" stroke="#9ca3af" label={{ value: 'Seconds', position: 'insideBottom', offset: -5 }} />
                <YAxis stroke="#9ca3af" label={{ value: 'WPM', angle: -90, position: 'insideLeft' }} />
                <Tooltip contentStyle={{ background: '#1f2937', border: '1px solid #374151' }} />
                <Line type="monotone" dataKey="wpm" stroke="#3b82f6" strokeWidth={2} dot={false} />
              </LineChart>
            </ResponsiveContainer>
          </ChartCard>

          <ChartCard title="Accuracy Over Time">
            <ResponsiveContainer width="100%" height={250}>
              <LineChart data={metrics.accuracy.accuracy_over_time}>
                <CartesianGrid strokeDasharray="3 3" stroke="#374151" />
                <XAxis dataKey="timestamp" stroke="#9ca3af" label={{ value: 'Seconds', position: 'insideBottom', offset: -5 }} />
                <YAxis stroke="#9ca3af" domain={[0, 100]} label={{ value: 'Accuracy %', angle: -90, position: 'insideLeft' }} />
                <Tooltip contentStyle={{ background: '#1f2937', border: '1px solid #374151' }} />
                <Line type="monotone" dataKey="accuracy" stroke="#10b981" strokeWidth={2} dot={false} />
              </LineChart>
            </ResponsiveContainer>
          </ChartCard>
        </motion.div>

        {/* Charts Row 2: Error Distribution and Symbol Accuracy */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.3 }}
          style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 24, marginBottom: 40 }}
        >
          {errorData.length > 0 && (
            <ChartCard title="Error Rate by Symbol Type">
              <ResponsiveContainer width="100%" height={250}>
                <BarChart data={errorData}>
                  <CartesianGrid strokeDasharray="3 3" stroke="#374151" />
                  <XAxis dataKey="symbol" stroke="#9ca3af" />
                  <YAxis stroke="#9ca3af" label={{ value: 'Error Rate %', angle: -90, position: 'insideLeft' }} />
                  <Tooltip contentStyle={{ background: '#1f2937', border: '1px solid #374151' }} />
                  <Bar dataKey="errorRate" fill="#ef4444" />
                </BarChart>
              </ResponsiveContainer>
            </ChartCard>
          )}

          {symbolAccuracyData.length > 0 && (
            <ChartCard title="Symbol Mastery">
              <ResponsiveContainer width="100%" height={250}>
                <BarChart data={symbolAccuracyData}>
                  <CartesianGrid strokeDasharray="3 3" stroke="#374151" />
                  <XAxis dataKey="category" stroke="#9ca3af" />
                  <YAxis stroke="#9ca3af" domain={[0, 100]} label={{ value: 'Accuracy %', angle: -90, position: 'insideLeft' }} />
                  <Tooltip contentStyle={{ background: '#1f2937', border: '1px solid #374151' }} />
                  <Bar dataKey="accuracy" fill="#10b981" />
                </BarChart>
              </ResponsiveContainer>
            </ChartCard>
          )}
        </motion.div>

        {/* Typing Profile Radar */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.4 }}
          style={{ marginBottom: 40 }}
        >
          <ChartCard title="Typing Profile">
            <ResponsiveContainer width="100%" height={300}>
              <RadarChart data={radarData}>
                <PolarGrid stroke="#374151" />
                <PolarAngleAxis dataKey="skill" stroke="#9ca3af" />
                <PolarRadiusAxis angle={90} domain={[0, 100]} stroke="#9ca3af" />
                <Radar name="Performance" dataKey="value" stroke="#3b82f6" fill="#3b82f6" fillOpacity={0.5} />
              </RadarChart>
            </ResponsiveContainer>
          </ChartCard>
        </motion.div>

        {/* Insights */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.5 }}
          style={{ marginBottom: 40 }}
        >
          <h2 style={{ fontSize: 24, fontWeight: 600, marginBottom: 20 }}>Analysis</h2>

          <div style={{ display: 'grid', gap: 16 }}>
            {insights.strengths.length > 0 && (
              <InsightCard title="Strengths" items={insights.strengths} color="#10b981" />
            )}

            {insights.weaknesses.length > 0 && (
              <InsightCard title="Areas to Improve" items={insights.weaknesses} color="#f59e0b" />
            )}

            {insights.recommendations.length > 0 && (
              <InsightCard title="Recommendations" items={insights.recommendations} color="#3b82f6" />
            )}
          </div>
        </motion.div>

        {/* Actions */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.6 }}
          style={{ display: 'flex', gap: 16, justifyContent: 'center' }}
        >
          <button className="btn btn-primary" onClick={() => navigate('/')}>
            Practice Again
          </button>
          <button className="btn" onClick={() => navigate('/history')}>
            View History
          </button>
        </motion.div>
      </div>
    </>
  )
}

function MetricCard({ label, value, subtext }: { label: string; value: string; subtext: string }) {
  return (
    <div style={{ padding: 20, background: '#1f2937', borderRadius: 8, border: '1px solid #374151' }}>
      <div style={{ fontSize: 12, color: '#9ca3af', marginBottom: 4, textTransform: 'uppercase' }}>
        {label}
      </div>
      <div style={{ fontSize: 28, fontWeight: 700, marginBottom: 4 }}>
        {value}
      </div>
      <div style={{ fontSize: 12, color: '#9ca3af' }}>
        {subtext}
      </div>
    </div>
  )
}

function ChartCard({ title, children }: { title: string; children: React.ReactNode }) {
  return (
    <div style={{ padding: 24, background: '#1f2937', borderRadius: 8, border: '1px solid #374151' }}>
      <h3 style={{ fontSize: 16, fontWeight: 600, marginBottom: 16 }}>{title}</h3>
      {children}
    </div>
  )
}

function InsightCard({ title, items, color }: { title: string; items: string[]; color: string }) {
  return (
    <div style={{ padding: 20, background: '#1f2937', borderRadius: 8, border: '1px solid #374151' }}>
      <h3 style={{ fontSize: 16, fontWeight: 600, marginBottom: 12, color }}>{title}</h3>
      <ul style={{ listStyle: 'none', padding: 0, margin: 0 }}>
        {items.map((item, i) => (
          <li key={i} style={{ padding: '8px 0', borderBottom: i < items.length - 1 ? '1px solid #374151' : 'none', fontSize: 14, color: '#d1d5db' }}>
            • {item}
          </li>
        ))}
      </ul>
    </div>
  )
}

