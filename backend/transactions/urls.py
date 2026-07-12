"""
transactions/urls.py
=====================
Purpose: Wire TransactionViewSet to URLs using DRF's Router.

How Router works:
  Normally you'd write each URL manually:
    path('transactions/', TransactionList.as_view())
    path('transactions/<int:pk>/', TransactionDetail.as_view())
    ...etc

  With Router, you just register the ViewSet ONCE and it auto-generates:
    GET    /api/transactions/      → list
    POST   /api/transactions/      → create
    GET    /api/transactions/{id}/ → retrieve
    PUT    /api/transactions/{id}/ → update
    PATCH  /api/transactions/{id}/ → partial_update
    DELETE /api/transactions/{id}/ → destroy

Interview Question:
  Q: "What's the difference between DefaultRouter and SimpleRouter?"
  A: DefaultRouter also generates a browsable API root at '/'
     SimpleRouter only generates the resource endpoints.
     Both are fine — DefaultRouter is more useful during development.
"""

from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import TransactionViewSet

# Create a router instance
router = DefaultRouter()

# Register the ViewSet with the router
# 'transactions' → the URL prefix (e.g., /api/transactions/)
# TransactionViewSet → the ViewSet class
# basename='transaction' → used for naming URL patterns
#   e.g., 'transaction-list', 'transaction-detail'
router.register(r'transactions', TransactionViewSet, basename='transaction')

# router.urls contains all the auto-generated URL patterns
# We include them in our urlpatterns list
urlpatterns = [
    path('', include(router.urls)),
]
