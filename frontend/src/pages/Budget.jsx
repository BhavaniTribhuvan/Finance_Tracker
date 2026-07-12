/**
 * src/pages/Budget.jsx
 * =====================
 * Purpose: Full CRUD interface for budgets.
 *
 * Features:
 *  - List all budgets in a card grid
 *  - Add new budget via modal form
 *  - Edit existing budget (pre-fill form)
 *  - Delete a budget
 *
 * Same patterns as Transactions.jsx — good practice to see
 * how the same pattern scales across different features.
 */

import React, { useState, useEffect } from 'react';
import Navbar from '../components/Navbar';
import axiosInstance from '../api/axios';

const EMPTY_FORM = {
  category: '',
  monthly_limit: '',
};

const CATEGORIES = [
  'Salary', 'Food', 'Rent', 'Transport', 'Shopping',
  'Entertainment', 'Healthcare', 'Education', 'Utilities', 'Other'
];

function Budget() {
  const [budgets, setBudgets]       = useState([]);
  const [loading, setLoading]       = useState(true);
  const [error, setError]           = useState('');

  const [showModal, setShowModal]   = useState(false);
  const [editingId, setEditingId]   = useState(null);
  const [form, setForm]             = useState(EMPTY_FORM);
  const [formError, setFormError]   = useState('');
  const [submitting, setSubmitting] = useState(false);

  useEffect(() => {
    fetchBudgets();
  }, []);

  const fetchBudgets = async () => {
    try {
      const response = await axiosInstance.get('budgets/');
      setBudgets(response.data);
    } catch (err) {
      setError('Failed to load budgets.');
    } finally {
      setLoading(false);
    }
  };

  const handleChange = (e) => {
    const { name, value } = e.target;
    setForm(prev => ({ ...prev, [name]: value }));
  };

  const openAddModal = () => {
    setForm(EMPTY_FORM);
    setEditingId(null);
    setFormError('');
    setShowModal(true);
  };

  const openEditModal = (budget) => {
    setForm({
      category: budget.category,
      monthly_limit: budget.monthly_limit,
    });
    setEditingId(budget.id);
    setFormError('');
    setShowModal(true);
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setFormError('');
    setSubmitting(true);

    try {
      if (editingId) {
        // PUT /api/budgets/{id}/ — Update budget
        await axiosInstance.put(`budgets/${editingId}/`, form);
      } else {
        // POST /api/budgets/ — Create budget
        await axiosInstance.post('budgets/', form);
      }
      setShowModal(false);
      fetchBudgets();
    } catch (err) {
      const data = err.response?.data;
      if (data) {
        // Handle unique_together error (duplicate category)
        if (data.non_field_errors) {
          setFormError('You already have a budget for this category.');
        } else {
          const firstKey = Object.keys(data)[0];
          setFormError(`${firstKey}: ${data[firstKey]}`);
        }
      } else {
        setFormError('Something went wrong.');
      }
    } finally {
      setSubmitting(false);
    }
  };

  const handleDelete = async (id) => {
    if (!window.confirm('Delete this budget?')) return;
    try {
      await axiosInstance.delete(`budgets/${id}/`);
      // Optimistic update: remove from state immediately
      setBudgets(prev => prev.filter(b => b.id !== id));
    } catch (err) {
      setError('Failed to delete budget.');
    }
  };

  if (loading) return (<><Navbar /><div className="spinner"></div></>);

  return (
    <>
      <Navbar />
      <div className="page">
        <div className="page-header">
          <h1 className="page-title">Monthly Budgets</h1>
          <button className="btn btn-primary" onClick={openAddModal}>
            + Add Budget
          </button>
        </div>

        {error && <div className="alert alert-error">{error}</div>}

        {budgets.length === 0 ? (
          <div className="card">
            <div className="empty-state">
              <div className="empty-state-icon">📋</div>
              <p className="empty-state-text">No budgets created yet.</p>
              <p style={{ color: 'var(--gray-400)', marginTop: '0.5rem', fontSize: '0.875rem' }}>
                Set monthly limits for your spending categories.
              </p>
            </div>
          </div>
        ) : (
          /* Budget Cards Grid */
          <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fill, minmax(280px, 1fr))', gap: '1.5rem' }}>
            {budgets.map((budget) => (
              <div key={budget.id} className="card" style={{ position: 'relative' }}>
                {/* Category icon + name */}
                <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', marginBottom: '0.75rem' }}>
                  <div>
                    <p style={{ fontSize: '0.75rem', color: 'var(--gray-400)', fontWeight: 600, textTransform: 'uppercase', letterSpacing: '0.05em' }}>
                      Monthly Budget
                    </p>
                    <h3 style={{ fontSize: '1.25rem', fontWeight: 700, color: 'var(--gray-900)', marginTop: '0.25rem' }}>
                      {budget.category}
                    </h3>
                  </div>
                  <div style={{ display: 'flex', gap: '0.5rem' }}>
                    <button className="btn btn-outline btn-sm" onClick={() => openEditModal(budget)}>
                      Edit
                    </button>
                    <button className="btn btn-danger btn-sm" onClick={() => handleDelete(budget.id)}>
                      Del
                    </button>
                  </div>
                </div>

                {/* Budget limit */}
                <div style={{
                  background: 'var(--primary-light)',
                  borderRadius: 'var(--radius-md)',
                  padding: '0.75rem 1rem',
                  display: 'flex',
                  justifyContent: 'space-between',
                  alignItems: 'center'
                }}>
                  <span style={{ fontSize: '0.875rem', color: 'var(--primary-dark)', fontWeight: 600 }}>
                    Monthly Limit
                  </span>
                  <span style={{ fontSize: '1.5rem', fontWeight: 800, color: 'var(--primary)' }}>
                    ₹{parseFloat(budget.monthly_limit).toLocaleString()}
                  </span>
                </div>

                {/* Created date */}
                <p style={{ fontSize: '0.75rem', color: 'var(--gray-400)', marginTop: '0.75rem' }}>
                  Created: {new Date(budget.created_at).toLocaleDateString()}
                </p>
              </div>
            ))}
          </div>
        )}
      </div>

      {/* Add/Edit Modal */}
      {showModal && (
        <div className="modal-overlay" onClick={() => setShowModal(false)}>
          <div className="modal" onClick={(e) => e.stopPropagation()}>
            <h2 className="modal-title">
              {editingId ? 'Edit Budget' : 'Create Budget'}
            </h2>

            {formError && <div className="alert alert-error">{formError}</div>}

            <form onSubmit={handleSubmit}>
              <div className="form-group">
                <label className="form-label">Category</label>
                <select
                  name="category"
                  className="form-select"
                  value={form.category}
                  onChange={handleChange}
                  required
                  /* Disable category change on edit — it's part of unique_together */
                  disabled={!!editingId}
                >
                  <option value="">-- Select Category --</option>
                  {CATEGORIES.map(cat => (
                    <option key={cat} value={cat}>{cat}</option>
                  ))}
                </select>
                {editingId && (
                  <p style={{ fontSize: '0.75rem', color: 'var(--gray-400)', marginTop: '0.25rem' }}>
                    Category cannot be changed after creation.
                  </p>
                )}
              </div>

              <div className="form-group">
                <label className="form-label">Monthly Limit (₹)</label>
                <input
                  name="monthly_limit"
                  type="number"
                  step="0.01"
                  min="1"
                  className="form-input"
                  placeholder="e.g. 5000.00"
                  value={form.monthly_limit}
                  onChange={handleChange}
                  required
                />
              </div>

              <div className="modal-actions">
                <button type="button" className="btn btn-outline" onClick={() => setShowModal(false)}>
                  Cancel
                </button>
                <button type="submit" className="btn btn-primary" disabled={submitting}>
                  {submitting ? 'Saving...' : (editingId ? 'Update Budget' : 'Create Budget')}
                </button>
              </div>
            </form>
          </div>
        </div>
      )}
    </>
  );
}

export default Budget;
