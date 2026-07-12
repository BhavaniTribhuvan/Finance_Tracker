/**
 * src/pages/Register.jsx
 * =======================
 * Purpose: Registration page — creates a new user account.
 *
 * Flow:
 *  1. User fills out username, email, password
 *  2. POST /api/register/ → user created in Django
 *  3. Redirect to /login with a success message
 *
 * Same patterns as Login.jsx:
 *  - Controlled inputs with useState
 *  - async/await API call with try/catch
 *  - Loading and error state management
 */

import React, { useState } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import axiosInstance from '../api/axios';

function Register() {
  // Form state
  const [username, setUsername] = useState('');
  const [email, setEmail]       = useState('');
  const [password, setPassword] = useState('');
  const [confirm, setConfirm]   = useState('');  // Password confirmation

  // UI state
  const [loading, setLoading]   = useState(false);
  const [error, setError]       = useState('');
  const [success, setSuccess]   = useState('');

  const navigate = useNavigate();

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError('');
    setSuccess('');

    // Client-side validation: do passwords match?
    // This check happens in the browser before any API call
    if (password !== confirm) {
      setError('Passwords do not match.');
      return; // Stop here — don't make the API call
    }

    setLoading(true);

    try {
      // POST /api/register/ with user data
      // Django returns { message: "User created successfully", user: {...} }
      await axiosInstance.post('register/', {
        username,
        email,
        password,
      });

      // Show success message, then redirect to login after 2 seconds
      setSuccess('Account created successfully! Redirecting to login...');
      setTimeout(() => navigate('/login'), 2000);

    } catch (err) {
      // Django returns field-level errors as an object:
      // { "username": ["A user with that username already exists."] }
      const data = err.response?.data;

      if (data) {
        // Extract the first error message from the errors object
        const firstKey = Object.keys(data)[0];
        const firstMessage = Array.isArray(data[firstKey])
          ? data[firstKey][0]
          : data[firstKey];
        setError(`${firstKey}: ${firstMessage}`);
      } else {
        setError('Registration failed. Please try again.');
      }
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="auth-container">
      <div className="auth-card">
        <h1 className="auth-title">Create Account</h1>
        <p className="auth-subtitle">Start tracking your finances today</p>

        {error   && <div className="alert alert-error">{error}</div>}
        {success && <div className="alert alert-success">{success}</div>}

        <form onSubmit={handleSubmit}>
          <div className="form-group">
            <label className="form-label" htmlFor="reg-username">Username</label>
            <input
              id="reg-username"
              type="text"
              className="form-input"
              placeholder="Choose a username"
              value={username}
              onChange={(e) => setUsername(e.target.value)}
              required
              autoFocus
            />
          </div>

          <div className="form-group">
            <label className="form-label" htmlFor="reg-email">Email</label>
            <input
              id="reg-email"
              type="email"
              className="form-input"
              placeholder="your@email.com"
              value={email}
              onChange={(e) => setEmail(e.target.value)}
            />
          </div>

          <div className="form-group">
            <label className="form-label" htmlFor="reg-password">Password</label>
            <input
              id="reg-password"
              type="password"
              className="form-input"
              placeholder="Minimum 8 characters"
              value={password}
              onChange={(e) => setPassword(e.target.value)}
              required
              minLength={8}
            />
          </div>

          <div className="form-group">
            <label className="form-label" htmlFor="reg-confirm">Confirm Password</label>
            <input
              id="reg-confirm"
              type="password"
              className="form-input"
              placeholder="Repeat your password"
              value={confirm}
              onChange={(e) => setConfirm(e.target.value)}
              required
            />
          </div>

          <button
            type="submit"
            className="btn btn-primary btn-full"
            disabled={loading}
            style={{ marginTop: '0.5rem' }}
          >
            {loading ? 'Creating account...' : 'Create Account'}
          </button>
        </form>

        <p style={{ textAlign: 'center', marginTop: '1.5rem', color: 'var(--gray-500)', fontSize: '0.875rem' }}>
          Already have an account?{' '}
          <Link to="/login" className="link">Sign in</Link>
        </p>
      </div>
    </div>
  );
}

export default Register;
