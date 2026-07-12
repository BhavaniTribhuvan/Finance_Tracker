"""
budgets/serializers.py
=======================
Purpose: Serialize Budget model data for the API.

Same pattern as TransactionSerializer:
  - user is read_only (set from JWT token in the view)
  - Validate monthly_limit is positive
  - ModelSerializer auto-maps all fields from the Budget model
"""

from rest_framework import serializers
from .models import Budget


class BudgetSerializer(serializers.ModelSerializer):
    """
    Serializer for Budget model.
    Handles reading and writing budget data.
    """

    class Meta:
        model = Budget
        fields = [
            'id',             # Auto PK
            'user',           # ForeignKey (read-only, set from JWT)
            'category',       # Budget category name
            'monthly_limit',  # Max spending allowed
            'created_at',     # Auto-timestamp
        ]

        # Same security pattern as TransactionSerializer:
        # user and created_at cannot be set by the client
        read_only_fields = ['id', 'user', 'created_at']

    def validate_monthly_limit(self, value):
        """
        Validate that monthly_limit is a positive number.
        Called automatically during serializer.is_valid()
        """
        if value <= 0:
            raise serializers.ValidationError(
                "Monthly limit must be a positive number."
            )
        return value

    def validate_category(self, value):
        """
        Normalize category to title case.
        So 'food', 'FOOD', 'Food' all become 'Food'.
        This prevents duplicate budgets with different cases.
        e.g., user can't have 'food' AND 'Food' budgets.
        """
        # title() converts 'food expenses' → 'Food Expenses'
        return value.strip().title()
