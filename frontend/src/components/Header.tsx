import { Link } from 'react-router-dom'
import { useAuthStore } from '@/store/auth'

export function Header() {
  const { isAuthenticated, logout } = useAuthStore()

  return (
    <header style={{
      display: 'flex',
      justifyContent: 'space-between',
      alignItems: 'center',
      padding: '16px 32px',
      background: 'rgba(15, 23, 42, 0.8)',
      backdropFilter: 'blur(10px)',
      borderBottom: '1px solid rgba(30, 41, 59, 0.8)',
    }}>
      <Link to="/" style={{ textDecoration: 'none' }}>
        <h1 style={{
          fontSize: 24,
          fontWeight: 800,
          background: 'linear-gradient(to right, #60a5fa, #a78bfa)',
          WebkitBackgroundClip: 'text',
          WebkitTextFillColor: 'transparent',
          backgroundClip: 'text',
          margin: 0
        }}>
          Syntax
        </h1>
      </Link>
      <nav style={{ display: 'flex', alignItems: 'center', gap: 24 }}>
        <Link to="/" style={{
          textDecoration: 'none',
          color: '#cbd5e1',
          fontSize: 14,
          fontWeight: 500,
          transition: 'color 0.2s'
        }}>
          Home
        </Link>
        {isAuthenticated() ? (
          <>
            <Link to="/history" style={{
              textDecoration: 'none',
              color: '#cbd5e1',
              fontSize: 14,
              fontWeight: 500
            }}>
              History
            </Link>
            <button
              onClick={logout}
              style={{
                background: 'none',
                border: 'none',
                color: '#94a3b8',
                cursor: 'pointer',
                fontSize: 14,
                fontWeight: 500,
                padding: 0,
                transition: 'color 0.2s'
              }}
            >
              Logout
            </button>
          </>
        ) : (
          <>
            <Link to="/login" style={{
              textDecoration: 'none',
              color: '#cbd5e1',
              fontSize: 14,
              fontWeight: 500
            }}>
              Login
            </Link>
            <Link to="/register" style={{
              textDecoration: 'none',
              padding: '8px 16px',
              background: 'linear-gradient(135deg, #3b82f6 0%, #2563eb 100%)',
              color: '#ffffff',
              fontSize: 14,
              fontWeight: 600,
              borderRadius: 6,
              transition: 'transform 0.2s'
            }}>
              Sign Up
            </Link>
          </>
        )}
      </nav>
    </header>
  )
}

