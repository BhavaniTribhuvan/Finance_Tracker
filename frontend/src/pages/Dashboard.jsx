/**
 * src/pages/Dashboard.jsx
 * ========================
 * Purpose: Shows a summary of the user's financial health.
 * Displays: total income, total expense, balance, transaction count,
 * and a budget usage breakdown with progress bars.
 *
 * React concept — useEffect():
 *  Runs AFTER the component renders.
 *  Used for side-effects like fetching data from an API.
 *  The [] dependency array means "run only once when the component mounts"
 *  (equivalent to componentDidMount in class components).
 *
 * Interview Question:
 *  Q: "When does useEffect run?"
 *  A: After every render by default.
 *     With [] → only on mount (component first appears).
 *     With [value] → whenever 'value' changes.
 *     With cleanup function → also runs before unmount.
 */

import React, { useState, useEffect } from 'react';
import Navbar from '../components/Navbar';
import axiosInstance from '../api/axios';

function Dashboard() {
  // State for the dashboard data from /api/dashboard/
  const [data, setData]       = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError]     = useState('');

  // useEffect: fetch dashboard data when component mounts
  useEffect(() => {
    const fetchDashboard = async () => {
      try {
        // GET /api/dashboard/ — Axios interceptor adds JWT header automatically
        const response = await axiosInstance.get('dashboard/');
        setData(response.data);  // Store in state → triggers re-render
      } catch (err) {
        setError('Failed to load dashboard data.');
      } finally {
        setLoading(false);
      }
    };

    fetchDashboard();
  }, []); // [] = run once on mount

  // Helper: calculate progress bar percentage (capped at 100%)
  const getProgressPercent = (spent, limit) => {
    const pct = (parseFloat(spent) / parseFloat(limit)) * 100;
    return Math.min(pct, 100);  // Never exceed 100%
  };

  // Helper: choose progress bar color based on spending level
  const getProgressClass = (spent, limit) => {
    const pct = (parseFloat(spent) / parseFloat(limit)) * 100;
    if (pct >= 100) return 'over';      // Red — over budget
    if (pct >= 80)  return 'warning';   // Amber — approaching limit
    return '';                           // Green — healthy
  };

  if (loading) return (
    <>
      <Navbar />
      <div className="spinner"></div>
    </>
  );

  if (error) return (
    <>
      <Navbar />
      <div className="page">
        <div className="alert alert-error">{error}</div>
      </div>
    </>
  );

  return (
    <>
      <Navbar />
      <div className="page">
        {/* Page Header */}
        <div className="page-header">
          <h1 className="page-title">Dashboard</h1>
          <span style={{ color: 'var(--gray-500)', fontSize: '0.875rem' }}>
            Your financial overview
          </span>
        </div>

        {/* ---- Stats Cards Grid ---- */}
        <div className="stats-grid">
          <div className="stat-card income">
            <p className="stat-label">Total Income</p>
            <p className="stat-value">₹{parseFloat(data.total_income).toLocaleString()}</p>
          </div>

          <div className="stat-card expense">
            <p className="stat-label">Total Expenses</p>
            <p className="stat-value">₹{parseFloat(data.total_expense).toLocaleString()}</p>
          </div>

          <div className="stat-card balance">
            <p className="stat-label">Balance</p>
            <p className="stat-value"
               style={{ color: parseFloat(data.balance) >= 0 ? 'var(--success)' : 'var(--danger)' }}>
              ₹{parseFloat(data.balance).toLocaleString()}
            </p>
          </div>

          <div className="stat-card count">
            <p className="stat-label">Transactions</p>
            <p className="stat-value">{data.transaction_count}</p>
          </div>
        </div>

        {/* ---- Budget Overview ---- */}
        <div className="card">
          <h2 style={{ fontSize: '1.25rem', fontWeight: 700, marginBottom: '1.5rem', color: 'var(--gray-900)' }}>
            📊 Budget Overview — This Month
          </h2>

          {data.budgets.length === 0 ? (
            <div className="empty-state">
              <div className="empty-state-icon">📋</div>
              <p className="empty-state-text">No budgets set yet.</p>
              <p style={{ color: 'var(--gray-400)', marginTop: '0.5rem', fontSize: '0.875rem' }}>
                Go to the Budget page to create your first budget.
              </p>
            </div>
          ) : (
            data.budgets.map((budget) => (
              <div key={budget.id} className="budget-item">
                <div className="budget-header">
                  <span className="budget-category">{budget.category}</span>
                  <span className="budget-amounts">
                    ₹{parseFloat(budget.spent_this_month).toLocaleString()}
                    {' '}/{' '}
                    ₹{parseFloat(budget.monthly_limit).toLocaleString()}
                    {budget.over_budget && (
                      <span style={{ color: 'var(--danger)', marginLeft: '0.5rem', fontWeight: 700 }}>
                        ⚠️ Over Budget!
                      </span>
                    )}
                  </span>
                </div>

                {/* Progress Bar */}
                <div className="progress-bar-bg">
                  <div
                    className={`progress-bar-fill ${getProgressClass(budget.spent_this_month, budget.monthly_limit)}`}
                    style={{ width: `${getProgressPercent(budget.spent_this_month, budget.monthly_limit)}%` }}
                  ></div>
                </div>

                <p style={{ fontSize: '0.75rem', color: 'var(--gray-500)', marginTop: '0.25rem' }}>
                  ₹{parseFloat(budget.remaining).toLocaleString()} remaining
                </p>
              </div>
            ))
          )}
        </div>
      </div>
    </>
  );
}

export default Dashboard;
