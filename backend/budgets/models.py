"""
budgets/models.py
==================
Purpose: Define the Budget database model.

A Budget represents a monthly spending limit for a category.
Example: {"category": "Food", "monthly_limit": 5000.00}

How it relates to Transaction:
  - Budget has no direct ForeignKey to Transaction
  - The Dashboard view will JOIN them in Python logic:
    "Show me all Food transactions this month vs Food budget limit"
  - This is intentionally simple — no complex DB relationships needed

Interview Question:
  Q: "Why not add a ForeignKey from Budget to Transaction?"
  A: "They're related conceptually but not structurally.
      A budget is a LIMIT, not a record of spending.
      We compute the spending dynamically from transactions.
      Keeping them separate follows the Single Responsibility Principle."

  Q: "What does unique_together do?"
  A: "It creates a composite unique constraint in the database.
      So a user can have one budget per category — they can't have
      two 'Food' budgets for the same user. The DB enforces this."
"""

from django.db import models
from django.contrib.auth.models import User


class Budget(models.Model):
    """
    Represents a monthly budget limit for a specific category.
    
    A user can set one budget per category.
    Example: User 1 has a Food budget of $500/month.
    """

    # Link to the user — each budget belongs to one user
    # related_name='budgets' → lets you do user.budgets.all()
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='budgets'
    )

    # The category this budget applies to
    # Should ideally match categories used in Transaction model
    # e.g., "Food", "Rent", "Transport", "Entertainment"
    category = models.CharField(max_length=100)

    # The maximum amount allowed to spend in this category per month
    monthly_limit = models.DecimalField(max_digits=10, decimal_places=2)

    # Timestamp: when was this budget created?
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        # unique_together: A user cannot have two budgets for the same category
        # This creates a DB-level UNIQUE constraint on (user, category)
        # The database will reject duplicates — even if our code has a bug!
        unique_together = ['user', 'category']

        # Default ordering: alphabetical by category name
        ordering = ['category']

    def __str__(self):
        return f"{self.user.username} - {self.category}: {self.monthly_limit}/month"
