import { useState } from 'react'
import { useNavigate, Link } from 'react-router-dom'
import { Header } from '@/components/Header'
import { api } from '@/api/client'
import { useAuthStore } from '@/store/auth'

export function Login() {
  const [email, setEmail] = useState('')
  const [password, setPassword] = useState('')
  const [error, setError] = useState<string | null>(null)
  const [loading, setLoading] = useState(false)
  const navigate = useNavigate()
  const { setToken } = useAuthStore()

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault()
    setError(null)
    setLoading(true)

    try {
      const result = await api.login(email, password)
      setToken(result.access_token)
      navigate('/')
    } catch (e) {
      setError(e instanceof Error ? e.message : 'Login failed')
    } finally {
      setLoading(false)
    }
  }

  return (
    <>
      <Header />
      <div className="container" style={{ maxWidth: 400, marginTop: 60 }}>
        <div className="card">
          <h2 style={{ marginBottom: 24, textAlign: 'center' }}>Login</h2>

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
              />
            </div>

            <button
              type="submit"
              className="btn btn-primary"
              style={{ width: '100%', marginTop: 8 }}
              disabled={loading}
            >
              {loading ? 'Logging in...' : 'Login'}
            </button>
          </form>

          <p style={{ marginTop: 16, textAlign: 'center', fontSize: 14, color: '#9ca3af' }}>
            Don't have an account? <Link to="/register" style={{ color: '#4f46e5' }}>Register</Link>
          </p>
        </div>
      </div>
    </>
  )
}

