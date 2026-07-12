"""
accounts/urls.py
=================
Purpose: Define URL patterns for the accounts app.

How it works:
  The root urls.py (core/urls.py) includes this file with:
      path('api/', include('accounts.urls'))

  So when Django sees: POST /api/register/
    1. 'api/' → matched in core/urls.py → delegates to accounts/urls.py
    2. 'register/' → matched here → calls RegisterView

URL Pattern structure:
  path(route, view, name)
    - route: the URL pattern string
    - view: the view class/function to call (use .as_view() for class-based views)
    - name: a string identifier used with reverse() or {% url %} in templates
            e.g., reverse('register') → '/api/register/'
"""

from django.urls import path
from .views import RegisterView  # Import our RegisterView from views.py

urlpatterns = [
    # POST /api/register/ → RegisterView
    # .as_view() converts the class-based view to a callable function
    # Django requires this for class-based views
    path('register/', RegisterView.as_view(), name='register'),
]
