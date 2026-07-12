# Personal Finance Tracker

This is a full-stack personal finance application built using Django REST Framework (DRF) on the backend and React on the frontend. The project is designed to demonstrate clean RESTful API design, database relationship design, stateless JWT authentication, and seamless React-to-API communication.

## Core Features

* **JWT Authentication:** Secure token-based registration and login flows using SimpleJWT. Access tokens and refresh tokens are handled automatically via frontend interceptors.
* **Transaction Management:** Full CRUD capabilities for tracking income and expenses under custom categories.
* **Budget Tracking:** Set monthly limits on specific spending categories. The application automatically calculates progress and alerts you if a category exceeds its monthly limit.
* **Summary Dashboard:** Provides dynamic aggregations for total income, total expenses, current balance, and real-time budget usage tracking.

## Backend Architecture

The backend is built with Django 4.2 and DRF, backed by SQLite. It is structured into three clean apps:
* **accounts:** Handles user registration and interfaces with Django's built-in authentication system.
* **transactions:** Manages the Transaction schema, views, and permission scopes.
* **budgets:** Manages category spending limits and contains the dashboard aggregation logic.

Authentication is configured stateless, meaning Django does not maintain database session records. Instead, it decodes and validates incoming JSON Web Tokens (JWT) on each request.

## Frontend Architecture

The frontend is a React single-page application (SPA). Key implementation details:
* **Routing:** Handled via React Router, configured with protected routes to guard pages from unauthenticated users.
* **API Client:** Pre-configured Axios instance. It features a request interceptor to auto-inject the active Bearer token, and a response interceptor that catches 401 errors, requests a fresh access token using the refresh token, and retries the original request.
* **Styling:** Custom CSS built with CSS custom properties (variables) for consistent colors, layout variables, and typography. No heavy external visual frameworks (like Tailwind or Bootstrap) were used.

---

## Getting Started

### Prerequisites
* Python 3.10+
* Node.js 18+
* Git

### Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/yourusername/personal-finance-tracker.git
   cd personal-finance-tracker
   ```

2. **Backend Setup:**
   ```bash
   cd backend
   python -m venv venv

   # Activate virtual environment
   # On Windows:
   .\venv\Scripts\activate
   # On Mac/Linux:
   source venv/bin/activate

   # Install dependencies
   pip install -r requirements.txt

   # Prepare and run database migrations
   python manage.py makemigrations
   python manage.py migrate

   # Create an administrative user (optional)
   python manage.py createsuperuser

   # Run the server
   python manage.py runserver
   ```
   The backend API will run on `http://localhost:8000/`.

3. **Frontend Setup:**
   ```bash
   # In a new terminal window
   cd frontend
   npm install
   npm start
   ```
   The application UI will run on `http://localhost:3000/`.

---

## API Endpoints

### Authentication
* `POST /api/register/` - Create a new user account.
* `POST /api/token/` - Login and obtain a JWT access/refresh token pair.
* `POST /api/token/refresh/` - Exchange a refresh token for a new access token.

### Transactions
* `GET /api/transactions/` - Retrieve all transactions for the authenticated user.
* `POST /api/transactions/` - Create a new transaction.
* `PUT /api/transactions/<id>/` - Update an existing transaction.
* `DELETE /api/transactions/<id>/` - Delete a transaction.

### Budgets
* `GET /api/budgets/` - List all category budget limits.
* `POST /api/budgets/` - Set a new budget limit.
* `PUT /api/budgets/<id>/` - Modify a budget limit.
* `DELETE /api/budgets/<id>/` - Remove a budget limit.

### Summary
* `GET /api/dashboard/` - Fetch total income, total expense, balance, and progress on defined category budgets.
