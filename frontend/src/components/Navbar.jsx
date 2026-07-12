/**
 * src/components/Navbar.jsx
 * ==========================
 * Purpose: Top navigation bar shown on all protected pages.
 *
 * How it works:
 *  - Reads username from localStorage (stored at login)
 *  - Shows links to Dashboard, Transactions, Budget
 *  - Logout button clears localStorage and redirects to login
 *
 * React concept — useNavigate():
 *  The hook from React Router that lets you programmatically
 *  navigate to a URL (instead of clicking a link).
 *  Used here for logout redirect.
 *
 * React concept — NavLink:
 *  Like <Link> but adds an 'active' CSS class when the current
 *  URL matches the link's 'to' prop. Perfect for highlighting
 *  the current page in the nav.
 */

import React from 'react';
import { NavLink, useNavigate } from 'react-router-dom';

function Navbar() {
  // useNavigate: gives us a function to redirect programmatically
  const navigate = useNavigate();

  // Read the username from localStorage (saved during login)
  const username = localStorage.getItem('username') || 'User';

  const handleLogout = () => {
    // Clear all stored tokens and user info
    localStorage.removeItem('access_token');
    localStorage.removeItem('refresh_token');
    localStorage.removeItem('username');

    // Redirect to login page using React Router
    navigate('/login');
  };

  return (
    <nav className="navbar">
      {/* Brand logo/name — links to dashboard */}
      <NavLink to="/dashboard" className="navbar-brand">
        💰 FinanceTracker
      </NavLink>

      {/* Navigation links */}
      <ul className="navbar-links">
        <li>
          {/* NavLink automatically adds className="active" when on /dashboard */}
          <NavLink to="/dashboard">Dashboard</NavLink>
        </li>
        <li>
          <NavLink to="/transactions">Transactions</NavLink>
        </li>
        <li>
          <NavLink to="/budget">Budget</NavLink>
        </li>
        <li style={{ color: 'rgba(255,255,255,0.6)', fontSize: '0.875rem' }}>
          👤 {username}
        </li>
        <li>
          <button className="navbar-logout" onClick={handleLogout}>
            Logout
          </button>
        </li>
      </ul>
    </nav>
  );
}

export default Navbar;
