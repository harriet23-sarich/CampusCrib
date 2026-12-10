import { useState } from 'react'
import { Link } from 'react-router-dom'

const DJANGO_LOGIN_URL = 'http://localhost:8000/accounts/login/'

function EyeIcon() {
  return (
    <svg
      width="20"
      height="20"
      viewBox="0 0 24 24"
      fill="none"
      stroke="currentColor"
      strokeWidth="2"
      strokeLinecap="round"
      strokeLinejoin="round"
    >
      <path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12Z" />
      <circle cx="12" cy="12" r="3" />
    </svg>
  )
}

function EyeOffIcon() {
  return (
    <svg
      width="20"
      height="20"
      viewBox="0 0 24 24"
      fill="none"
      stroke="currentColor"
      strokeWidth="2"
      strokeLinecap="round"
      strokeLinejoin="round"
    >
      <path d="m3 3 18 18" />
      <path d="M10.6 10.6a2 2 0 0 0 2.8 2.8" />
      <path d="M9.9 5.2A11 11 0 0 1 12 5c6.4 0 10 7 10 7a15 15 0 0 1-3 3.8" />
      <path d="M6.6 6.6C3.6 8.5 2 12 2 12s3.6 7 10 7a10 10 0 0 0 4-.8" />
    </svg>
  )
}

function getCookie(name) {
  const cookies = document.cookie.split(';')

  for (let cookie of cookies) {
    cookie = cookie.trim()

    if (cookie.startsWith(name + '=')) {
      return decodeURIComponent(cookie.substring(name.length + 1))
    }
  }

  return null
}

function Login() {
  const [showPassword, setShowPassword] = useState(false)
  const [username, setUsername] = useState('')
  const [password, setPassword] = useState('')
  const [error, setError] = useState('')
  const [loading, setLoading] = useState(false)

  const handleLogin = async (e) => {
    e.preventDefault()

    setError('')
    setLoading(true)

    try {
      const csrfResponse = await fetch(DJANGO_LOGIN_URL, {
        method: 'GET',
        credentials: 'include',
      })

      if (!csrfResponse.ok) {
        throw new Error('Unable to connect to the login service.')
      }

      const csrfToken = getCookie('csrftoken')

      if (!csrfToken) {
        throw new Error('Could not obtain security token. Please try again.')
      }

      const response = await fetch(DJANGO_LOGIN_URL, {
        method: 'POST',
        credentials: 'include',
        headers: {
          'Content-Type': 'application/x-www-form-urlencoded',
          'X-CSRFToken': csrfToken,
          'Accept': 'application/json',
        },
        body: new URLSearchParams({
          username,
          password,
        }),
      })

      const data = await response.json()

      if (!response.ok) {
        throw new Error(data.message || 'Login failed. Please try again.')
      }

      if (data.success && data.redirect_url) {
        window.location.href = `http://localhost:8000${data.redirect_url}`
      } else {
        throw new Error('Unable to complete login.')
      }

    } catch (err) {
      setError(
        err.message || 'Something went wrong. Please try again.'
      )
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="login-page">
      <div className="login-panel">

        <h1 className="login-logo">
          Campus<span>Crib</span>
        </h1>

        <p className="login-tagline">
          Find your perfect student accommodation.
          Your next home starts here.
        </p>

        <form className="login-form" onSubmit={handleLogin}>

          <div className="login-field">
            <label htmlFor="username">Username</label>

            <input
              type="text"
              id="username"
              placeholder="Enter your username"
              value={username}
              onChange={(e) => setUsername(e.target.value)}
              required
            />
          </div>

          <div className="login-field">
            <label htmlFor="password">Password</label>

            <div className="password-wrapper">
              <input
                type={showPassword ? 'text' : 'password'}
                id="password"
                placeholder="Enter your password"
                value={password}
                onChange={(e) => setPassword(e.target.value)}
                required
              />

              <button
                type="button"
                className="password-toggle"
                onClick={() => setShowPassword(!showPassword)}
                aria-label={showPassword ? 'Hide password' : 'Show password'}
              >
                {showPassword ? <EyeIcon /> : <EyeOffIcon />}
              </button>
            </div>
          </div>

          {error && (
            <p className="login-error" role="alert">
              {error}
            </p>
          )}

          <button type="submit" disabled={loading}>
            {loading ? 'Logging in...' : 'Login to CampusCrib'}
          </button>

        </form>

        <p className="register-link">
          New to CampusCrib?{' '}
          <Link to="/register">
            Register as a student
          </Link>
        </p>

        <p className="login-copyright">
          © 2026 CampusCrib. All rights reserved.
        </p>

      </div>
    </div>
  )
}

export default Login

