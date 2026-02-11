import { useState, useEffect } from 'react'
import { useNavigate } from 'react-router-dom'
import { motion } from 'framer-motion'
import { Header } from '@/components/Header'
import { api } from '@/api/client'
import type { Language } from '@/types'

const DURATIONS = [5, 10, 15] // minutes

export function NewHome() {
  const [languages, setLanguages] = useState<Language[]>([])
  const [selectedLanguage, setSelectedLanguage] = useState<string | null>(null)
  const [selectedDuration, setSelectedDuration] = useState<number>(10)
  const [loading, setLoading] = useState(true)
  const [starting, setStarting] = useState(false)
  const [error, setError] = useState<string | null>(null)
  const navigate = useNavigate()

  useEffect(() => {
    api.getLanguages()
      .then(data => {
        setLanguages(data.languages)
        if (data.languages.length > 0) {
          // Default to Python
          const defaultLang = data.languages.find(l => l.language === 'python') || data.languages[0]
          setSelectedLanguage(defaultLang.language)
        }
      })
      .catch(e => setError(e.message))
      .finally(() => setLoading(false))
  }, [])

  const handleStart = async () => {
    if (!selectedLanguage) return

    setStarting(true)
    setError(null)

    try {
      const session = await api.startTypingSession({
        language: selectedLanguage,
        duration_minutes: selectedDuration,
      })
      navigate(`/typing/${session.session_token}`)
    } catch (e) {
      setError(e instanceof Error ? e.message : 'Failed to start session')
      setStarting(false)
    }
  }

  if (loading) {
    return (
      <div style={{
        height: '100vh',
        display: 'flex',
        alignItems: 'center',
        justifyContent: 'center',
        background: '#0f172a'
      }}>
        <div style={{ fontSize: 18, color: '#9ca3af' }}>Loading...</div>
      </div>
    )
  }

  return (
    <div style={{
      minHeight: '100vh',
      background: 'linear-gradient(to bottom, #0f172a, #1e293b)',
      color: '#f8fafc'
    }}>
      <Header />

      <div className="container" style={{ maxWidth: 1000, margin: '0 auto', padding: '60px 20px' }}>
        {/* Hero Section */}
        <motion.div
          initial={{ opacity: 0, y: 30 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.7 }}
          style={{ textAlign: 'center', marginBottom: 80 }}
        >
          <motion.h1
            style={{
              fontSize: 64,
              fontWeight: 800,
              marginBottom: 20,
              lineHeight: 1.1,
              background: 'linear-gradient(to right, #60a5fa, #a78bfa)',
              WebkitBackgroundClip: 'text',
              WebkitTextFillColor: 'transparent',
              backgroundClip: 'text'
            }}
          >
            Master Code Typing
          </motion.h1>
          <motion.p
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            transition={{ delay: 0.2 }}
            style={{
              fontSize: 22,
              color: '#cbd5e1',
              maxWidth: 700,
              margin: '0 auto',
              lineHeight: 1.6,
              fontWeight: 400
            }}
          >
            Train your programming syntax fluency through progressive typing practice.
            <br />
            <span style={{ color: '#94a3b8' }}>No algorithms. No puzzles. Pure syntax mastery.</span>
          </motion.p>
        </motion.div>

        {error && (
          <motion.div
            initial={{ opacity: 0, scale: 0.95 }}
            animate={{ opacity: 1, scale: 1 }}
            style={{
              padding: 16,
              background: 'rgba(220, 38, 38, 0.1)',
              border: '1px solid rgba(220, 38, 38, 0.3)',
              borderRadius: 12,
              marginBottom: 32,
              textAlign: 'center',
              color: '#fca5a5'
            }}
          >
            {error}
          </motion.div>
        )}

        {/* Language Selection */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.6, delay: 0.1 }}
          style={{ marginBottom: 48 }}
        >
          <h2 style={{
            fontSize: 20,
            fontWeight: 600,
            marginBottom: 20,
            color: '#e2e8f0',
            letterSpacing: '-0.01em'
          }}>
            Choose Your Language
          </h2>
          <div style={{
            display: 'grid',
            gridTemplateColumns: 'repeat(auto-fit, minmax(160px, 1fr))',
            gap: 14,
          }}>
            {languages.map((lang) => (
              <motion.button
                key={lang.language}
                whileHover={{ scale: 1.03, y: -2 }}
                whileTap={{ scale: 0.97 }}
                onClick={() => setSelectedLanguage(lang.language)}
                style={{
                  padding: '20px 24px',
                  background: selectedLanguage === lang.language
                    ? 'linear-gradient(135deg, #3b82f6 0%, #2563eb 100%)'
                    : '#1e293b',
                  border: selectedLanguage === lang.language
                    ? '2px solid #60a5fa'
                    : '2px solid #334155',
                  borderRadius: 12,
                  cursor: 'pointer',
                  transition: 'all 0.2s cubic-bezier(0.4, 0, 0.2, 1)',
                  textAlign: 'center',
                  boxShadow: selectedLanguage === lang.language
                    ? '0 10px 30px -10px rgba(59, 130, 246, 0.5)'
                    : 'none'
                }}
              >
                <div style={{
                  fontSize: 18,
                  fontWeight: 600,
                  marginBottom: 6,
                  color: selectedLanguage === lang.language ? '#ffffff' : '#f1f5f9'
                }}>
                  {lang.display_name}
                </div>
                <div style={{
                  fontSize: 13,
                  color: selectedLanguage === lang.language ? '#bfdbfe' : '#94a3b8'
                }}>
                  {lang.snippet_count} snippets
                </div>
              </motion.button>
            ))}
          </div>
        </motion.div>

        {/* Duration Selection */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.6, delay: 0.2 }}
          style={{ marginBottom: 48 }}
        >
          <h2 style={{
            fontSize: 20,
            fontWeight: 600,
            marginBottom: 20,
            color: '#e2e8f0',
            letterSpacing: '-0.01em'
          }}>
            Session Duration
          </h2>
          <div style={{ display: 'flex', gap: 14 }}>
            {DURATIONS.map((duration) => (
              <motion.button
                key={duration}
                whileHover={{ scale: 1.03, y: -2 }}
                whileTap={{ scale: 0.97 }}
                onClick={() => setSelectedDuration(duration)}
                style={{
                  flex: 1,
                  padding: '20px 32px',
                  background: selectedDuration === duration
                    ? 'linear-gradient(135deg, #3b82f6 0%, #2563eb 100%)'
                    : '#1e293b',
                  border: selectedDuration === duration
                    ? '2px solid #60a5fa'
                    : '2px solid #334155',
                  borderRadius: 12,
                  cursor: 'pointer',
                  transition: 'all 0.2s cubic-bezier(0.4, 0, 0.2, 1)',
                  fontSize: 18,
                  fontWeight: 600,
                  color: selectedDuration === duration ? '#ffffff' : '#f1f5f9',
                  boxShadow: selectedDuration === duration
                    ? '0 10px 30px -10px rgba(59, 130, 246, 0.5)'
                    : 'none'
                }}
              >
                {duration} min
              </motion.button>
            ))}
          </div>
        </motion.div>

        {/* Start Button */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.6, delay: 0.3 }}
          style={{ textAlign: 'center', marginBottom: 60 }}
        >
          <motion.button
            whileHover={{ scale: 1.05 }}
            whileTap={{ scale: 0.95 }}
            onClick={handleStart}
            disabled={!selectedLanguage || starting}
            style={{
              padding: '18px 56px',
              fontSize: 20,
              fontWeight: 600,
              background: starting || !selectedLanguage
                ? '#475569'
                : 'linear-gradient(135deg, #3b82f6 0%, #2563eb 100%)',
              color: '#ffffff',
              border: 'none',
              borderRadius: 12,
              cursor: starting || !selectedLanguage ? 'not-allowed' : 'pointer',
              boxShadow: starting || !selectedLanguage
                ? 'none'
                : '0 20px 40px -10px rgba(59, 130, 246, 0.5)',
              transition: 'all 0.3s cubic-bezier(0.4, 0, 0.2, 1)',
            }}
          >
            {starting ? 'Starting...' : 'Start Practice'}
          </motion.button>
        </motion.div>

        {/* Features */}
        <motion.div
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
          transition={{ duration: 0.6, delay: 0.4 }}
          style={{
            display: 'grid',
            gridTemplateColumns: 'repeat(auto-fit, minmax(280px, 1fr))',
            gap: 24,
            marginTop: 80
          }}
        >
          <FeatureCard
            title="Progressive Difficulty"
            description="Snippets adapt to your performance, increasing in complexity as you improve."
          />
          <FeatureCard
            title="Deep Analytics"
            description="Comprehensive metrics on speed, accuracy, symbol mastery, and typing patterns."
          />
          <FeatureCard
            title="No Friction"
            description="Start practicing immediately. Authentication only required for history tracking."
          />
        </motion.div>
      </div>
    </div>
  )
}

function FeatureCard({ title, description }: { title: string; description: string }) {
  return (
    <motion.div
      whileHover={{ y: -4 }}
      style={{
        padding: 28,
        background: 'rgba(30, 41, 59, 0.5)',
        border: '1px solid rgba(51, 65, 85, 0.8)',
        borderRadius: 12,
        backdropFilter: 'blur(10px)',
        transition: 'transform 0.2s'
      }}
    >
      <h3 style={{
        fontSize: 18,
        fontWeight: 600,
        marginBottom: 10,
        color: '#f1f5f9'
      }}>
        {title}
      </h3>
      <p style={{
        fontSize: 15,
        color: '#94a3b8',
        lineHeight: 1.6
      }}>
        {description}
      </p>
    </motion.div>
  )
}

