# 💰 Personal Finance Tracker

> A full-stack web application for tracking personal income, expenses, and budgets — built with Django REST Framework + React.

![Project Status](https://img.shields.io/badge/status-in%20development-yellow)
![Python](https://img.shields.io/badge/Python-3.10+-blue)
![Django](https://img.shields.io/badge/Django-4.2-green)
![React](https://img.shields.io/badge/React-18-61DAFB)

---

## 📋 Project Overview

The **Personal Finance Tracker** is a learning-focused full-stack project that demonstrates:

- **RESTful API design** with Django REST Framework
- **JWT-based authentication** (login, register, token refresh)
- **CRUD operations** for Transactions and Budgets
- **React frontend** communicating with a Django backend via Axios
- **SQLite database** with proper relational design

This project is ideal for interview preparation and understanding how modern web applications are structured.

---

## 🛠️ Tech Stack

| Layer       | Technology              | Purpose                          |
|-------------|-------------------------|----------------------------------|
| Frontend    | React 18                | User interface                   |
| HTTP Client | Axios                   | API requests from React          |
| Routing     | React Router v6         | Page navigation                  |
| Backend     | Django 4.2              | Web framework                    |
| REST API    | Django REST Framework   | API endpoints & serializers      |
| Auth        | SimpleJWT               | JSON Web Token authentication    |
| Database    | SQLite                  | Data storage (file-based)        |
| Dev Tools   | VS Code, Postman, Git   | Development & testing            |

---

## 🏗️ Architecture

```
Browser (React)
     │
     │ HTTP Requests (Axios)
     ▼
Django REST Framework
     │
     ├── /accounts/    → Register, Login, JWT
     ├── /transactions/ → CRUD for transactions
     ├── /budgets/     → CRUD for budgets
     └── /dashboard/   → Aggregated stats
     │
     ▼
SQLite Database
```

---

## 📁 Folder Structure

```
finance-tracker/
│
├── backend/                    # Django backend
│   ├── core/                   # Main Django project settings
│   │   ├── settings.py         # Configuration
│   │   ├── urls.py             # Root URL routing
│   │   └── wsgi.py             # WSGI server entry point
│   │
│   ├── accounts/               # User auth app
│   │   ├── models.py           # User model (uses Django's built-in)
│   │   ├── serializers.py      # Register/Login serializers
│   │   ├── views.py            # Register view
│   │   └── urls.py             # /register endpoint
│   │
│   ├── transactions/           # Transaction CRUD app
│   │   ├── models.py           # Transaction model
│   │   ├── serializers.py      # Transaction serializer
│   │   ├── views.py            # CRUD viewset
│   │   └── urls.py             # /transactions endpoints
│   │
│   ├── budgets/                # Budget CRUD app
│   │   ├── models.py           # Budget model
│   │   ├── serializers.py      # Budget serializer
│   │   ├── views.py            # CRUD viewset + dashboard
│   │   └── urls.py             # /budgets + /dashboard endpoints
│   │
│   ├── manage.py               # Django management CLI
│   └── requirements.txt        # Python dependencies
│
├── frontend/                   # React frontend
│   ├── public/
│   │   └── index.html
│   ├── src/
│   │   ├── components/
│   │   │   └── Navbar.jsx      # Navigation bar
│   │   ├── pages/
│   │   │   ├── Login.jsx       # Login page
│   │   │   ├── Register.jsx    # Register page
│   │   │   ├── Dashboard.jsx   # Stats overview
│   │   │   ├── Transactions.jsx# Transaction list + form
│   │   │   └── Budget.jsx      # Budget list + form
│   │   ├── api/
│   │   │   └── axios.js        # Axios instance with JWT headers
│   │   ├── App.jsx             # Router + route definitions
│   │   └── index.js            # React entry point
│   └── package.json            # Node dependencies
│
├── .gitignore
└── README.md
```

---

## 🌐 API Reference

### Authentication
| Method | Endpoint              | Description              | Auth Required |
|--------|-----------------------|--------------------------|---------------|
| POST   | `/api/register/`      | Create new user account  | ❌            |
| POST   | `/api/token/`         | Login (get JWT tokens)   | ❌            |
| POST   | `/api/token/refresh/` | Refresh access token     | ❌            |

### Transactions
| Method | Endpoint                    | Description           | Auth Required |
|--------|-----------------------------|-----------------------|---------------|
| GET    | `/api/transactions/`        | List all transactions | ✅            |
| POST   | `/api/transactions/`        | Create transaction    | ✅            |
| PUT    | `/api/transactions/{id}/`   | Update transaction    | ✅            |
| DELETE | `/api/transactions/{id}/`   | Delete transaction    | ✅            |

### Budgets
| Method | Endpoint              | Description       | Auth Required |
|--------|-----------------------|-------------------|---------------|
| GET    | `/api/budgets/`       | List all budgets  | ✅            |
| POST   | `/api/budgets/`       | Create budget     | ✅            |
| PUT    | `/api/budgets/{id}/`  | Update budget     | ✅            |
| DELETE | `/api/budgets/{id}/`  | Delete budget     | ✅            |

### Dashboard
| Method | Endpoint          | Description                    | Auth Required |
|--------|-------------------|--------------------------------|---------------|
| GET    | `/api/dashboard/` | Total income, expense, balance | ✅            |

---

## ⚙️ Installation & Setup

### Prerequisites
- Python 3.10+
- Node.js 18+
- Git

### Backend Setup

```bash
# 1. Clone the repository
git clone https://github.com/yourusername/finance-tracker.git
cd finance-tracker

# 2. Create and activate virtual environment
cd backend
python -m venv venv

# Windows
venv\Scripts\activate

# Mac/Linux
source venv/bin/activate

# 3. Install Python dependencies
pip install -r requirements.txt

# 4. Run database migrations
python manage.py makemigrations
python manage.py migrate

# 5. Create a superuser (optional, for Django admin)
python manage.py createsuperuser

# 6. Start the Django server
python manage.py runserver
```

### Frontend Setup

```bash
# 1. Navigate to frontend folder
cd ../frontend

# 2. Install Node dependencies
npm install

# 3. Start React development server
npm start
```

### Access the App
| Service         | URL                          |
|-----------------|------------------------------|
| React Frontend  | http://localhost:3000        |
| Django API      | http://localhost:8000/api/   |
| Django Admin    | http://localhost:8000/admin/ |

---

## 📸 Screenshots

> *(Screenshots will be added after frontend is complete)*

| Page         | Screenshot |
|--------------|------------|
| Login        | Coming soon |
| Dashboard    | Coming soon |
| Transactions | Coming soon |
| Budgets      | Coming soon |

---

## 🚀 Future Enhancements

- [ ] Charts and data visualization (Chart.js)
- [ ] Export transactions to CSV/PDF
- [ ] Email notifications for budget alerts
- [ ] Recurring transactions
- [ ] Multi-currency support
- [ ] Mobile-responsive design improvements
- [ ] Deployment to Heroku / Railway
- [ ] Docker containerization
- [ ] Unit tests with pytest

---

## 🎯 Interview Topics Covered

- Django ORM and model relationships
- RESTful API design principles
- JWT authentication flow
- React functional components and hooks
- Axios interceptors for token management
- CORS and cross-origin security
- SQLite database design

---

## 📝 License

This project is built for educational purposes.

---

*Built with ❤️ as a learning project for Django REST Framework & React*
