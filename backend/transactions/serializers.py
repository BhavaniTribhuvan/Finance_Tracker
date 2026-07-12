"""
transactions/serializers.py
============================
Purpose: Serialize/deserialize Transaction model data.

Key concept — read_only_fields:
  The 'user' field should NEVER be set by the client.
  The user is identified from the JWT token automatically.
  If we let the client set 'user', a user could create transactions
  for OTHER users — a serious security vulnerability!

  Solution: mark 'user' as read_only in the serializer,
  then set it manually in the view from request.user

Interview Question:
  Q: "How do you ensure a user can only access their own data?"
  A: Two layers of protection:
     1. Serializer: user field is read_only (client can't set it)
     2. View: filter queryset by request.user (can't see others' data)
     3. View: set user=request.user on create (can't create for others)
"""

from rest_framework import serializers
from .models import Transaction


class TransactionSerializer(serializers.ModelSerializer):
    """
    Serializer for Transaction model.
    Handles both reading (GET) and writing (POST/PUT) transactions.
    """

    class Meta:
        model = Transaction

        # Include all fields we want in the API response
        fields = [
            'id',           # Auto-generated PK — read-only by default
            'user',         # ForeignKey to User — we'll make this read-only
            'amount',       # Decimal amount
            'category',     # Category string
            'type',         # 'income' or 'expense'
            'description',  # Optional note
            'date',         # Transaction date
            'created_at',   # Auto-set timestamp — read-only
        ]

        # read_only_fields: these fields are INCLUDED in the response
        # but CANNOT be set by the client in the request body
        #
        # 'user' → set automatically from JWT token in the view
        # 'created_at' → set automatically by auto_now_add=True
        read_only_fields = ['id', 'user', 'created_at']

    def validate_amount(self, value):
        """
        Custom field-level validator for 'amount'.

        Django calls validate_<fieldname>() automatically during is_valid().
        This ensures the amount is always a positive number.

        value: the amount value from the request body (already converted to Decimal)
        returns: the validated value (pass-through if valid)
        raises: ValidationError if invalid (DRF returns 400 automatically)
        """
        if value <= 0:
            # This error message will appear in the API response
            raise serializers.ValidationError("Amount must be a positive number.")
        return value

    def validate_type(self, value):
        """
        Custom validator for 'type' field.
        Ensures it's either 'income' or 'expense' (case-insensitive).
        """
        # Normalize to lowercase so 'Income' and 'INCOME' both work
        value = value.lower()
        if value not in ['income', 'expense']:
            raise serializers.ValidationError("Type must be 'income' or 'expense'.")
        return value
