/**
 * src/App.jsx
 * ============
 * Purpose: Define all routes and protect them with auth checks.
 *
 * React Router concepts:
 *  <BrowserRouter> → enables URL-based routing in the browser
 *  <Routes>        → the container for all route definitions
 *  <Route>         → maps a URL path to a component
 *  <Navigate>      → programmatically redirects to another route
 *
 * Protected Routes:
 *  We check if an access_token exists in localStorage.
 *  If not → redirect to /login.
 *  This is a simple auth guard for learning purposes.
 *
 * Interview Question:
 *  Q: "How do you protect routes in React?"
 *  A: "Create a PrivateRoute component that checks if the user
 *      is authenticated. If yes, render the requested component.
 *      If no, redirect to /login using <Navigate to='/login' />."
 *
 *  Note: This is a basic client-side guard. The real protection
 *  is on the server — Django rejects requests without valid JWT.
 *  Client-side guards are just UX improvements.
 */

import React from 'react';
import { BrowserRouter, Routes, Route, Navigate } from 'react-router-dom';

// Import all pages
import Login        from './pages/Login';
import Register     from './pages/Register';
import Dashboard    from './pages/Dashboard';
import Transactions from './pages/Transactions';
import Budget       from './pages/Budget';

/**
 * PrivateRoute: A wrapper that checks authentication.
 *
 * If the user has an access_token → render the protected page (children)
 * If not → redirect to /login
 *
 * Usage: <PrivateRoute><Dashboard /></PrivateRoute>
 */
function PrivateRoute({ children }) {
  // Check if the user is logged in by looking for token in localStorage
  const isAuthenticated = !!localStorage.getItem('access_token');
  // !! converts a value to boolean: null → false, "eyJ..." → true

  if (!isAuthenticated) {
    // <Navigate> immediately redirects without rendering anything
    // replace=true prevents going back to the protected page with browser back button
    return <Navigate to="/login" replace />;
  }

  // User is authenticated — render the requested page
  return children;
}

function App() {
  return (
    // BrowserRouter: uses the HTML5 History API for clean URLs (/dashboard not /#/dashboard)
    <BrowserRouter>
      <Routes>
        {/* ---- Public Routes (no auth needed) ---- */}
        <Route path="/login"    element={<Login />} />
        <Route path="/register" element={<Register />} />

        {/* ---- Protected Routes (must be logged in) ---- */}
        <Route
          path="/dashboard"
          element={
            <PrivateRoute>
              <Dashboard />
            </PrivateRoute>
          }
        />
        <Route
          path="/transactions"
          element={
            <PrivateRoute>
              <Transactions />
            </PrivateRoute>
          }
        />
        <Route
          path="/budget"
          element={
            <PrivateRoute>
              <Budget />
            </PrivateRoute>
          }
        />

        {/* ---- Default Route ---- */}
        {/* If user visits /, redirect to dashboard (or login if not authed) */}
        <Route path="/" element={<Navigate to="/dashboard" replace />} />

        {/* ---- 404 Catch-all ---- */}
        {/* Any unrecognized URL goes to login */}
        <Route path="*" element={<Navigate to="/login" replace />} />
      </Routes>
    </BrowserRouter>
  );
}

export default App;
