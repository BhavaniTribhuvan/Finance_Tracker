/**
 * src/pages/Login.jsx
 * ====================
 * Purpose: Login page — sends credentials to /api/token/, stores JWT tokens.
 *
 * React concepts used:
 *  useState()    → manages form fields and loading/error state
 *  useNavigate() → redirects after successful login
 *
 * Flow:
 *  1. User enters username + password
 *  2. handleSubmit() calls POST /api/token/
 *  3. Django returns { access, refresh } tokens
 *  4. We store them in localStorage
 *  5. Redirect to /dashboard
 */

import React, { useState } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import axiosInstance from '../api/axios';

function Login() {
  // ---- State Management ----
  // Each useState() creates a state variable + a setter function
  // Changing state triggers a re-render of the component

  // Form field values
  const [username, setUsername] = useState('');
  const [password, setPassword] = useState('');

  // UI state
  const [loading, setLoading] = useState(false);  // Show spinner during API call
  const [error, setError]     = useState('');     // Show error message if login fails

  // useNavigate: programmatic navigation after login
  const navigate = useNavigate();

  const handleSubmit = async (e) => {
    // Prevent browser from refreshing the page on form submit
    e.preventDefault();

    // Reset previous errors and show loading state
    setError('');
    setLoading(true);

    try {
      // POST /api/token/ with username and password
      // axiosInstance auto-sets Content-Type: application/json
      const response = await axiosInstance.post('token/', {
        username: username,
        password: password,
      });

      // Django SimpleJWT returns:
      // { access: "eyJ...", refresh: "eyJ..." }
      const { access, refresh } = response.data;

      // Store tokens in localStorage so Axios interceptor
      // can add them to every future request
      localStorage.setItem('access_token', access);
      localStorage.setItem('refresh_token', refresh);
      localStorage.setItem('username', username);  // For navbar display

      // Redirect to Dashboard on success
      navigate('/dashboard');

    } catch (err) {
      // err.response.data contains the Django error message
      // e.g., {"detail": "No active account found with the given credentials"}
      setError(
        err.response?.data?.detail ||
        'Login failed. Please check your credentials.'
      );
    } finally {
      // Always hide the loading spinner (success or failure)
      setLoading(false);
    }
  };

  return (
    <div className="auth-container">
      <div className="auth-card">
        {/* Header */}
        <h1 className="auth-title">💰 FinanceTracker</h1>
        <p className="auth-subtitle">Sign in to manage your finances</p>

        {/* Error message — only shown if error state is set */}
        {error && <div className="alert alert-error">{error}</div>}

        {/* Login Form */}
        <form onSubmit={handleSubmit}>
          <div className="form-group">
            <label className="form-label" htmlFor="username">Username</label>
            <input
              id="username"
              type="text"
              className="form-input"
              placeholder="Enter your username"
              value={username}
              // onChange updates state on every keystroke
              // This is "controlled component" pattern in React
              onChange={(e) => setUsername(e.target.value)}
              required
              autoFocus
            />
          </div>

          <div className="form-group">
            <label className="form-label" htmlFor="password">Password</label>
            <input
              id="password"
              type="password"
              className="form-input"
              placeholder="Enter your password"
              value={password}
              onChange={(e) => setPassword(e.target.value)}
              required
            />
          </div>

          <button
            type="submit"
            className="btn btn-primary btn-full"
            disabled={loading}
            style={{ marginTop: '0.5rem' }}
          >
            {/* Conditional rendering: show spinner text while loading */}
            {loading ? 'Signing in...' : 'Sign In'}
          </button>
        </form>

        {/* Link to Register page */}
        <p style={{ textAlign: 'center', marginTop: '1.5rem', color: 'var(--gray-500)', fontSize: '0.875rem' }}>
          Don't have an account?{' '}
          <Link to="/register" className="link">Create one</Link>
        </p>
      </div>
    </div>
  );
}

export default Login;
