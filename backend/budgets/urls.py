"""
budgets/urls.py
================
Purpose: URL routing for budgets and the dashboard endpoint.

Two types of URL registration here:
  1. router.register() → auto-generates CRUD URLs for BudgetViewSet
  2. path('dashboard/') → manually adds the dashboard endpoint
                          (DashboardView is an APIView, not a ViewSet,
                           so Router can't auto-register it)

Why can't Router handle DashboardView?
  Router works with ViewSets (which have list, create, retrieve, etc.)
  DashboardView only has a GET method — it's a plain APIView.
  So we add it manually with path().
"""

from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import BudgetViewSet, DashboardView

# Create router and register Budget ViewSet
router = DefaultRouter()
router.register(r'budgets', BudgetViewSet, basename='budget')

urlpatterns = [
    # Auto-generated Budget CRUD URLs:
    #   GET/POST   /api/budgets/
    #   GET/PUT/DELETE /api/budgets/{id}/
    path('', include(router.urls)),

    # Manually added Dashboard URL:
    #   GET /api/dashboard/
    # .as_view() is required for class-based views (APIView)
    path('dashboard/', DashboardView.as_view(), name='dashboard'),
]
