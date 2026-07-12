/**
 * src/pages/Transactions.jsx
 * ==========================
 * Purpose: Full CRUD interface for transactions.
 *
 * Features:
 *  - List all transactions in a table
 *  - Add new transaction via a modal form
 *  - Edit existing transaction (pre-fills form)
 *  - Delete transaction with confirmation
 *
 * React concepts:
 *  useState() → form data, modal visibility, list of transactions
 *  useEffect() → fetch transactions on mount
 *  Conditional rendering → show/hide modal with {showModal && <Modal />}
 *
 * Interview Question:
 *  Q: "How do you handle create vs edit in the same form?"
 *  A: "Use an 'editingId' state. If null → creating new.
 *      If set → editing that record. The form fields are
 *      the same but the API call differs (POST vs PUT)."
 */

import React, { useState, useEffect } from 'react';
import Navbar from '../components/Navbar';
import axiosInstance from '../api/axios';

// Default empty form state — used for "Add" and to reset after submit
const EMPTY_FORM = {
  amount: '',
  category: '',
  type: 'expense',
  description: '',
  date: new Date().toISOString().split('T')[0], // Today's date: YYYY-MM-DD
};

// Common categories for the dropdown
const CATEGORIES = [
  'Salary', 'Food', 'Rent', 'Transport', 'Shopping',
  'Entertainment', 'Healthcare', 'Education', 'Utilities', 'Other'
];

function Transactions() {
  // ---- State ----
  const [transactions, setTransactions] = useState([]);  // List from API
  const [loading, setLoading]           = useState(true);
  const [error, setError]               = useState('');

  // Modal & form state
  const [showModal, setShowModal]   = useState(false);  // Is modal open?
  const [editingId, setEditingId]   = useState(null);   // null=creating, id=editing
  const [form, setForm]             = useState(EMPTY_FORM);
  const [formError, setFormError]   = useState('');
  const [submitting, setSubmitting] = useState(false);

  // ---- Fetch Transactions ----
  useEffect(() => {
    fetchTransactions();
  }, []);

  const fetchTransactions = async () => {
    try {
      const response = await axiosInstance.get('transactions/');
      // DRF returns an array: [{id, amount, ...}, ...]
      setTransactions(response.data);
    } catch (err) {
      setError('Failed to load transactions.');
    } finally {
      setLoading(false);
    }
  };

  // ---- Handle Form Input Changes ----
  // Single handler for ALL form fields using the field name
  const handleChange = (e) => {
    const { name, value } = e.target;
    // Spread existing form state and update only the changed field
    setForm(prev => ({ ...prev, [name]: value }));
  };

  // ---- Open Modal for Adding ----
  const openAddModal = () => {
    setForm(EMPTY_FORM);   // Reset form to empty
    setEditingId(null);    // null = we're creating, not editing
    setFormError('');
    setShowModal(true);
  };

  // ---- Open Modal for Editing ----
  const openEditModal = (transaction) => {
    // Pre-fill form with the transaction's existing values
    setForm({
      amount: transaction.amount,
      category: transaction.category,
      type: transaction.type,
      description: transaction.description || '',
      date: transaction.date,
    });
    setEditingId(transaction.id);  // Remember which transaction we're editing
    setFormError('');
    setShowModal(true);
  };

  // ---- Submit Form (Create or Update) ----
  const handleSubmit = async (e) => {
    e.preventDefault();
    setFormError('');
    setSubmitting(true);

    try {
      if (editingId) {
        // PUT /api/transactions/{id}/ — Update existing transaction
        await axiosInstance.put(`transactions/${editingId}/`, form);
      } else {
        // POST /api/transactions/ — Create new transaction
        await axiosInstance.post('transactions/', form);
      }

      // Close modal and refresh the list
      setShowModal(false);
      fetchTransactions();  // Re-fetch to get latest data

    } catch (err) {
      const data = err.response?.data;
      if (data) {
        const firstKey = Object.keys(data)[0];
        setFormError(`${firstKey}: ${data[firstKey]}`);
      } else {
        setFormError('Something went wrong. Please try again.');
      }
    } finally {
      setSubmitting(false);
    }
  };

  // ---- Delete Transaction ----
  const handleDelete = async (id) => {
    // Browser's built-in confirmation dialog
    if (!window.confirm('Delete this transaction?')) return;

    try {
      // DELETE /api/transactions/{id}/
      await axiosInstance.delete(`transactions/${id}/`);
      // Remove from state immediately (optimistic update)
      // This makes the UI feel instant — we don't wait for a re-fetch
      setTransactions(prev => prev.filter(t => t.id !== id));
    } catch (err) {
      setError('Failed to delete transaction.');
    }
  };

  if (loading) return (<><Navbar /><div className="spinner"></div></>);

  return (
    <>
      <Navbar />
      <div className="page">
        {/* Page Header */}
        <div className="page-header">
          <h1 className="page-title">Transactions</h1>
          <button className="btn btn-primary" onClick={openAddModal}>
            + Add Transaction
          </button>
        </div>

        {error && <div className="alert alert-error">{error}</div>}

        {/* Transactions Table */}
        {transactions.length === 0 ? (
          <div className="card">
            <div className="empty-state">
              <div className="empty-state-icon">💸</div>
              <p className="empty-state-text">No transactions yet.</p>
              <p style={{ color: 'var(--gray-400)', marginTop: '0.5rem', fontSize: '0.875rem' }}>
                Click "Add Transaction" to record your first one.
              </p>
            </div>
          </div>
        ) : (
          <div className="table-container">
            <table>
              <thead>
                <tr>
                  <th>Date</th>
                  <th>Category</th>
                  <th>Type</th>
                  <th>Description</th>
                  <th>Amount</th>
                  <th>Actions</th>
                </tr>
              </thead>
              <tbody>
                {transactions.map((t) => (
                  <tr key={t.id}>
                    <td>{t.date}</td>
                    <td style={{ fontWeight: 600 }}>{t.category}</td>
                    <td>
                      <span className={`badge badge-${t.type}`}>
                        {t.type}
                      </span>
                    </td>
                    <td style={{ color: 'var(--gray-500)' }}>
                      {t.description || '—'}
                    </td>
                    <td style={{
                      fontWeight: 700,
                      color: t.type === 'income' ? 'var(--success)' : 'var(--danger)'
                    }}>
                      {t.type === 'income' ? '+' : '-'}₹{parseFloat(t.amount).toLocaleString()}
                    </td>
                    <td>
                      <div style={{ display: 'flex', gap: '0.5rem' }}>
                        <button
                          className="btn btn-outline btn-sm"
                          onClick={() => openEditModal(t)}
                        >
                          Edit
                        </button>
                        <button
                          className="btn btn-danger btn-sm"
                          onClick={() => handleDelete(t.id)}
                        >
                          Delete
                        </button>
                      </div>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
      </div>

      {/* ---- Add/Edit Modal ---- */}
      {/* Conditional rendering: only mount the modal when showModal is true */}
      {showModal && (
        <div className="modal-overlay" onClick={() => setShowModal(false)}>
          {/* Stop click from bubbling up to overlay (which would close modal) */}
          <div className="modal" onClick={(e) => e.stopPropagation()}>
            <h2 className="modal-title">
              {editingId ? 'Edit Transaction' : 'Add Transaction'}
            </h2>

            {formError && <div className="alert alert-error">{formError}</div>}

            <form onSubmit={handleSubmit}>
              {/* Amount */}
              <div className="form-group">
                <label className="form-label">Amount (₹)</label>
                <input
                  name="amount"
                  type="number"
                  step="0.01"
                  min="0.01"
                  className="form-input"
                  placeholder="0.00"
                  value={form.amount}
                  onChange={handleChange}
                  required
                />
              </div>

              {/* Category */}
              <div className="form-group">
                <label className="form-label">Category</label>
                <select
                  name="category"
                  className="form-select"
                  value={form.category}
                  onChange={handleChange}
                  required
                >
                  <option value="">-- Select Category --</option>
                  {CATEGORIES.map(cat => (
                    <option key={cat} value={cat}>{cat}</option>
                  ))}
                </select>
              </div>

              {/* Type */}
              <div className="form-group">
                <label className="form-label">Type</label>
                <select
                  name="type"
                  className="form-select"
                  value={form.type}
                  onChange={handleChange}
                >
                  <option value="income">Income</option>
                  <option value="expense">Expense</option>
                </select>
              </div>

              {/* Date */}
              <div className="form-group">
                <label className="form-label">Date</label>
                <input
                  name="date"
                  type="date"
                  className="form-input"
                  value={form.date}
                  onChange={handleChange}
                  required
                />
              </div>

              {/* Description */}
              <div className="form-group">
                <label className="form-label">Description (optional)</label>
                <textarea
                  name="description"
                  className="form-input"
                  placeholder="Notes about this transaction..."
                  value={form.description}
                  onChange={handleChange}
                  rows={2}
                />
              </div>

              <div className="modal-actions">
                <button
                  type="button"
                  className="btn btn-outline"
                  onClick={() => setShowModal(false)}
                >
                  Cancel
                </button>
                <button
                  type="submit"
                  className="btn btn-primary"
                  disabled={submitting}
                >
                  {submitting ? 'Saving...' : (editingId ? 'Update' : 'Add Transaction')}
                </button>
              </div>
            </form>
          </div>
        </div>
      )}
    </>
  );
}

export default Transactions;
