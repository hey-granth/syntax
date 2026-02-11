import { useState } from 'react'
import { useNavigate, Link } from 'react-router-dom'
import { Header } from '@/components/Header'
import { api } from '@/api/client'

export function Register() {
  const [email, setEmail] = useState('')
  const [password, setPassword] = useState('')
  const [confirmPassword, setConfirmPassword] = useState('')
  const [error, setError] = useState<string | null>(null)
  const [loading, setLoading] = useState(false)
  const navigate = useNavigate()

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault()
    setError(null)

    if (password !== confirmPassword) {
      setError('Passwords do not match')
      return
    }

    if (password.length < 8) {
      setError('Password must be at least 8 characters')
      return
    }

    setLoading(true)

    try {
      await api.register(email, password)
      navigate('/login')
    } catch (e) {
      setError(e instanceof Error ? e.message : 'Registration failed')
    } finally {
      setLoading(false)
    }
  }

  return (
    <>
      <Header />
      <div className="container" style={{ maxWidth: 400, marginTop: 60 }}>
        <div className="card">
          <h2 style={{ marginBottom: 24, textAlign: 'center' }}>Register</h2>

          {error && (
            <div style={{ padding: 12, background: '#7f1d1d', borderRadius: 4, marginBottom: 16, fontSize: 14 }}>
              {error}
            </div>
          )}

          <form onSubmit={handleSubmit}>
            <div className="form-group">
              <label>Email</label>
              <input
                type="email"
                className="input"
                value={email}
                onChange={(e) => setEmail(e.target.value)}
                required
              />
            </div>

            <div className="form-group">
              <label>Password</label>
              <input
                type="password"
                className="input"
                value={password}
                onChange={(e) => setPassword(e.target.value)}
                required
                minLength={8}
              />
            </div>

            <div className="form-group">
              <label>Confirm Password</label>
              <input
                type="password"
                className="input"
                value={confirmPassword}
                onChange={(e) => setConfirmPassword(e.target.value)}
                required
              />
            </div>

            <button
              type="submit"
              className="btn btn-primary"
              style={{ width: '100%', marginTop: 8 }}
              disabled={loading}
            >
              {loading ? 'Creating account...' : 'Register'}
            </button>
          </form>

          <p style={{ marginTop: 16, textAlign: 'center', fontSize: 14, color: '#9ca3af' }}>
            Already have an account? <Link to="/login" style={{ color: '#4f46e5' }}>Login</Link>
          </p>
        </div>
      </div>
    </>
  )
}

