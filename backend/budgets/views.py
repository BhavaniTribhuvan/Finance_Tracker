"""
budgets/views.py
=================
Purpose: Handle Budget CRUD and Dashboard summary API.

Two views in this file:
  1. BudgetViewSet   → Full CRUD for budgets (same pattern as transactions)
  2. DashboardView   → GET /api/dashboard/ → totals for income, expense, balance

Key concept — Django ORM Aggregation:
  Instead of:
    transactions = Transaction.objects.filter(user=user, type='income')
    total = sum(t.amount for t in transactions)  # slow — loads all into memory

  We use:
    Transaction.objects.filter(...).aggregate(total=Sum('amount'))
    # This runs: SELECT SUM(amount) FROM transactions WHERE ...
    # The database does the math — much faster and efficient!

Interview Question:
  Q: "What is aggregate() vs annotate() in Django ORM?"
  A: aggregate() → returns a single dict with computed values for the whole queryset
                    e.g., {'total': Decimal('15000.00')}
     annotate()  → adds a computed field to EACH object in the queryset
                    e.g., each Budget gets a 'spent' field added to it
     
     Use aggregate() when you want ONE total for ALL records.
     Use annotate() when you want a value PER record.
"""

from rest_framework import viewsets, permissions
from rest_framework.views import APIView
from rest_framework.response import Response

# Django ORM aggregation functions
# Sum('amount') → SQL: SUM(amount)
from django.db.models import Sum

from .models import Budget
from .serializers import BudgetSerializer
from transactions.models import Transaction  # Cross-app import


class BudgetViewSet(viewsets.ModelViewSet):
    """
    ViewSet for Budget CRUD operations.

    Automatically provides:
      GET    /api/budgets/       → list all user's budgets
      POST   /api/budgets/       → create a new budget
      GET    /api/budgets/{id}/  → retrieve one budget
      PUT    /api/budgets/{id}/  → update a budget
      PATCH  /api/budgets/{id}/  → partially update
      DELETE /api/budgets/{id}/  → delete a budget

    Identical pattern to TransactionViewSet:
      - Filter queryset by request.user (security)
      - Inject request.user on create (security)
    """

    serializer_class = BudgetSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        """
        Return ONLY the budgets belonging to the logged-in user.
        Prevents users from seeing each other's budgets.
        """
        return Budget.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        """
        Inject request.user when creating a new budget.
        The user field is read_only in the serializer,
        so we set it here from the JWT token.
        """
        serializer.save(user=self.request.user)


class DashboardView(APIView):
    """
    GET /api/dashboard/

    Returns financial summary for the logged-in user:
    {
        "total_income": "15000.00",
        "total_expense": "8500.00",
        "balance": "6500.00",
        "transaction_count": 12,
        "budgets": [
            {
                "category": "Food",
                "monthly_limit": "5000.00",
                "spent_this_month": "3200.00",
                "remaining": "1800.00"
            },
            ...
        ]
    }

    Uses ORM aggregation for efficient DB-level calculations.
    """

    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        """
        Handle GET /api/dashboard/
        Compute income, expense, balance, and budget usage.
        """

        user = request.user  # Get user from JWT token

        # ---- Step 1: Get all user's transactions ----
        # We'll use this base queryset for multiple aggregations
        user_transactions = Transaction.objects.filter(user=user)

        # ---- Step 2: Calculate Total Income ----
        # aggregate() runs a single SQL query:
        # SELECT SUM(amount) FROM transactions
        #   WHERE user_id=X AND type='income'
        # Returns: {'total': Decimal('15000.00')} or {'total': None} if no records
        income_data = user_transactions.filter(type='income').aggregate(
            total=Sum('amount')
        )
        # Use 'or 0' to handle None (when user has no income transactions yet)
        total_income = income_data['total'] or 0

        # ---- Step 3: Calculate Total Expense ----
        expense_data = user_transactions.filter(type='expense').aggregate(
            total=Sum('amount')
        )
        total_expense = expense_data['total'] or 0

        # ---- Step 4: Calculate Balance ----
        # Simple math: what's left after expenses
        balance = total_income - total_expense

        # ---- Step 5: Count Total Transactions ----
        # .count() → SQL: SELECT COUNT(*) — very efficient
        transaction_count = user_transactions.count()

        # ---- Step 6: Budget vs Actual Spending ----
        # For each budget, calculate how much was spent in the CURRENT MONTH
        from datetime import date
        today = date.today()

        user_budgets = Budget.objects.filter(user=user)
        budget_summary = []

        for budget in user_budgets:
            # Filter expense transactions for this category in the current month
            # __year and __month are Django ORM field lookups
            # SQL: WHERE category=X AND type='expense'
            #        AND YEAR(date)=Y AND MONTH(date)=M
            spent_data = user_transactions.filter(
                type='expense',
                category__iexact=budget.category,  # case-insensitive match
                date__year=today.year,
                date__month=today.month
            ).aggregate(total=Sum('amount'))

            spent = spent_data['total'] or 0
            remaining = budget.monthly_limit - spent

            budget_summary.append({
                'id': budget.id,
                'category': budget.category,
                'monthly_limit': str(budget.monthly_limit),
                'spent_this_month': str(spent),
                'remaining': str(remaining),
                # over_budget is a boolean flag — easy for frontend to highlight
                'over_budget': spent > budget.monthly_limit,
            })

        # ---- Step 7: Build and return the response ----
        return Response({
            'total_income': str(total_income),
            'total_expense': str(total_expense),
            'balance': str(balance),
            'transaction_count': transaction_count,
            'budgets': budget_summary,
        })
