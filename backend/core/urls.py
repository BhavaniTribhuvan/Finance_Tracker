"""
Root URL Configuration
======================
This is the MASTER URL file for the entire Django project.
All URL routing starts here.

How Django URL routing works:
1. A request comes in (e.g., GET /api/transactions/)
2. Django checks this file first
3. It finds 'api/transactions/' matches 'api/'
4. It passes the request to transactions/urls.py
5. transactions/urls.py handles the rest

The 'api/' prefix before all routes is a REST API convention.
It separates API endpoints from admin/other routes clearly.
"""

from django.contrib import admin
from django.urls import path, include

# rest_framework_simplejwt provides pre-built views for JWT token handling
# TokenObtainPairView = POST /token/ → Login (returns access + refresh token)
# TokenRefreshView    = POST /token/refresh/ → Get new access token using refresh token
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

urlpatterns = [
    # ---- Django Admin ----
    # The built-in admin panel — great for debugging and managing data
    # Access at: http://localhost:8000/admin/
    path('admin/', admin.site.urls),

    # ---- JWT Authentication Endpoints ----
    # POST /api/token/ → Send {username, password} → Get {access, refresh} tokens
    # This is the LOGIN endpoint provided by SimpleJWT out of the box
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),

    # POST /api/token/refresh/ → Send {refresh} → Get new {access} token
    # Use this when the access token expires (every 60 mins in our config)
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),

    # ---- Our Custom Apps ----
    # include() delegates URL matching to each app's own urls.py
    # 'api/register/' → handled by accounts/urls.py
    path('api/', include('accounts.urls')),

    # 'api/transactions/' → handled by transactions/urls.py
    path('api/', include('transactions.urls')),

    # 'api/budgets/' and 'api/dashboard/' → handled by budgets/urls.py
    path('api/', include('budgets.urls')),
]
