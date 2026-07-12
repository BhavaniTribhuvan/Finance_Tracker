"""
Django Settings for Personal Finance Tracker
=============================================
This is the central configuration file for our Django project.
Every setting here affects how the entire application behaves.

Key concepts:
- INSTALLED_APPS: Tells Django which apps/features to enable
- MIDDLEWARE: Functions that process every request/response
- DATABASES: Where and how to store data
- AUTH_USER_MODEL: Which model represents a "User"
- REST_FRAMEWORK: Configuration for Django REST Framework
- SIMPLE_JWT: Configuration for JWT tokens
- CORS_*: Configuration for cross-origin requests from React
"""

from pathlib import Path
from datetime import timedelta  # Used for JWT token expiry times

# ============================================================
# BASE DIRECTORY
# ============================================================
# Build paths inside the project like this: BASE_DIR / 'subdir'
# Path(__file__) = this file's path
# .resolve().parent.parent = go up 2 levels to the backend/ folder
BASE_DIR = Path(__file__).resolve().parent.parent


# ============================================================
# SECURITY SETTINGS
# ============================================================
# SECRET_KEY: Used by Django to sign cookies, sessions, tokens
# NEVER share this in real projects — use environment variables
# For learning purposes, we keep it here
SECRET_KEY = 'django-insecure-finance-tracker-learning-project-secret-key-2024'

# DEBUG: Shows detailed error pages during development
# ALWAYS set to False in production (it leaks sensitive info!)
DEBUG = True

# ALLOWED_HOSTS: Which domain names can access this Django app
# Empty list is fine for local development with DEBUG=True
ALLOWED_HOSTS = ['localhost', '127.0.0.1']


# ============================================================
# INSTALLED APPS
# ============================================================
# Django only activates features from apps listed here.
# Order matters: django.contrib apps come first, then third-party, then yours.
INSTALLED_APPS = [
    # ---- Django Built-in Apps ----
    'django.contrib.admin',       # The /admin/ interface
    'django.contrib.auth',        # User authentication system
    'django.contrib.contenttypes',# Tracks all models across apps
    'django.contrib.sessions',    # Session management
    'django.contrib.messages',    # Flash messages
    'django.contrib.staticfiles', # Serve CSS/JS/images

    # ---- Third-Party Apps ----
    'rest_framework',             # Django REST Framework (DRF)
    'rest_framework_simplejwt',   # JWT authentication
    'corsheaders',                # Allow React to call our API

    # ---- Our Custom Apps ----
    'accounts',       # User registration and authentication
    'transactions',   # Income and expense tracking
    'budgets',        # Monthly budget limits
]


# ============================================================
# MIDDLEWARE
# ============================================================
# Middleware = functions that run on EVERY request AND response.
# Think of them as a pipeline: request goes in → gets processed → response comes out.
# ORDER IS CRITICAL! CorsMiddleware must be FIRST.
MIDDLEWARE = [
    # CORS must be first — it handles the pre-flight OPTIONS request
    # before Django even processes the actual request
    'corsheaders.middleware.CorsMiddleware',

    'django.middleware.security.SecurityMiddleware',      # Security headers
    'django.contrib.sessions.middleware.SessionMiddleware', # Session cookies
    'django.middleware.common.CommonMiddleware',           # URL normalization
    'django.middleware.csrf.CsrfViewMiddleware',           # CSRF protection
    'django.contrib.auth.middleware.AuthenticationMiddleware', # Attach user to request
    'django.contrib.messages.middleware.MessageMiddleware',  # Flash messages
    'django.middleware.clickjacking.XFrameOptionsMiddleware', # Clickjacking protection
]


# ============================================================
# URL CONFIGURATION
# ============================================================
# Tells Django where to find the root URL file
ROOT_URLCONF = 'core.urls'


# ============================================================
# TEMPLATES
# ============================================================
# We're building an API, so we barely use templates.
# But Django admin still needs this configured.
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'core.wsgi.application'


# ============================================================
# DATABASE CONFIGURATION
# ============================================================
# SQLite: A file-based database. Perfect for learning and development.
# The database is stored as a single file: db.sqlite3
# For production, you'd switch to PostgreSQL or MySQL.
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',  # Database driver
        'NAME': BASE_DIR / 'db.sqlite3',         # Path to the database file
    }
}


# ============================================================
# PASSWORD VALIDATION
# ============================================================
# Django enforces password strength by default.
# These validators check the password when a user registers.
AUTH_PASSWORD_VALIDATORS = [
    {
        # Password can't be too similar to username/email
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        # Password must be at least 8 characters
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    {
        # Password can't be a commonly used password (e.g., "password123")
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        # Password can't be entirely numeric
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]


# ============================================================
# LOCALIZATION
# ============================================================
LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'UTC'          # Store all times in UTC (best practice)
USE_I18N = True            # Internationalization support
USE_TZ = True              # Use timezone-aware datetimes


# ============================================================
# STATIC FILES
# ============================================================
STATIC_URL = 'static/'


# ============================================================
# DEFAULT PRIMARY KEY
# ============================================================
# All models get an 'id' field automatically.
# BigAutoField uses a 64-bit integer (can hold more records than AutoField)
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'


# ============================================================
# DJANGO REST FRAMEWORK CONFIGURATION
# ============================================================
# This configures how DRF handles authentication and permissions
# for ALL API endpoints unless overridden in individual views.
REST_FRAMEWORK = {
    # Default Authentication Classes
    # JWTAuthentication: DRF will look for 'Authorization: Bearer <token>'
    # in every request and validate the JWT token
    'DEFAULT_AUTHENTICATION_CLASSES': (
        'rest_framework_simplejwt.authentication.JWTAuthentication',
    ),

    # Default Permission Classes
    # IsAuthenticated: By default, every API endpoint requires login
    # Individual views can override this (e.g., Register doesn't need auth)
    'DEFAULT_PERMISSION_CLASSES': (
        'rest_framework.permissions.IsAuthenticated',
    ),
}


# ============================================================
# SIMPLE JWT CONFIGURATION
# ============================================================
# Controls how JWT tokens behave — expiry times, algorithm, etc.
SIMPLE_JWT = {
    # ACCESS_TOKEN_LIFETIME: How long the access token is valid
    # Access tokens are short-lived for security
    # If stolen, the attacker only has 60 minutes
    'ACCESS_TOKEN_LIFETIME': timedelta(minutes=60),

    # REFRESH_TOKEN_LIFETIME: How long the refresh token is valid
    # Refresh tokens are long-lived — used to get new access tokens
    # without logging in again
    'REFRESH_TOKEN_LIFETIME': timedelta(days=7),

    # ROTATE_REFRESH_TOKENS: Issue a new refresh token on every refresh
    # This means old refresh tokens become invalid (more secure)
    'ROTATE_REFRESH_TOKENS': True,

    # BLACKLIST_AFTER_ROTATION: After rotation, old token is blacklisted
    'BLACKLIST_AFTER_ROTATION': False,

    # Algorithm used to sign the token (industry standard)
    'ALGORITHM': 'HS256',

    # The prefix in the Authorization header: "Bearer <token>"
    'AUTH_HEADER_TYPES': ('Bearer',),
}


# ============================================================
# CORS CONFIGURATION
# ============================================================
# CORS = Cross-Origin Resource Sharing
# Without this, the browser BLOCKS requests from React (port 3000)
# to Django (port 8000) — they have different origins/ports.
#
# How it works:
# 1. Browser sends a "pre-flight" OPTIONS request to check if CORS is allowed
# 2. Django (via corsheaders) responds with allowed origins
# 3. Browser then sends the actual request
CORS_ALLOWED_ORIGINS = [
    # React development server runs on port 3000
    'http://localhost:3000',
    'http://127.0.0.1:3000',
]

# Allow cookies and Authorization headers to be sent cross-origin
CORS_ALLOW_CREDENTIALS = True
