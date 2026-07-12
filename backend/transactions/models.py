"""
transactions/models.py
=======================
Purpose: Define the Transaction database model (table).

How it works:
  - Each Python class that inherits from models.Model = one DB table
  - Each class attribute = one column in that table
  - Django's ORM translates Python code to SQL automatically

  When you run:
    python manage.py makemigrations  → Generates SQL migration files
    python manage.py migrate         → Executes the SQL on the DB

Database Table: transactions_transaction
(Django auto-prefixes with app name)

Columns:
  id          → auto-generated primary key (BigAutoField from settings)
  user        → ForeignKey to auth_user table (many transactions per user)
  amount      → decimal number (e.g., 1500.50)
  category    → text (e.g., "Food", "Rent", "Salary")
  type        → either 'income' or 'expense' (choices field)
  description → optional text note
  date        → the date of the transaction

Interview Question:
  Q: "What is a ForeignKey and what does on_delete=CASCADE mean?"
  A: ForeignKey creates a many-to-one relationship.
     CASCADE means: if the User is deleted, all their transactions
     are automatically deleted too. Other options:
     SET_NULL → set user field to null (requires null=True)
     PROTECT  → prevent deleting user if they have transactions
     SET_DEFAULT → set to a default value
"""

from django.db import models
from django.contrib.auth.models import User  # Built-in User model


class Transaction(models.Model):
    """
    Represents a single financial transaction (income or expense).
    
    Linked to a User via ForeignKey — each user can have many transactions,
    but each transaction belongs to exactly one user.
    """

    # ---- Transaction Type Choices ----
    # Using choices restricts the field to only these two values
    # It also auto-validates — Django will reject anything else
    # Convention: (stored_value, human_readable_label)
    INCOME = 'income'
    EXPENSE = 'expense'

    TRANSACTION_TYPE_CHOICES = [
        (INCOME, 'Income'),    # Stored as 'income' in DB, displayed as 'Income'
        (EXPENSE, 'Expense'),  # Stored as 'expense' in DB, displayed as 'Expense'
    ]

    # ---- Fields ----

    # ForeignKey: Links each transaction to a user
    # related_name='transactions' → lets you do user.transactions.all()
    # on_delete=CASCADE → delete all transactions if the user is deleted
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='transactions'  # Reverse access: user.transactions.all()
    )

    # DecimalField: Best for money — avoids floating point rounding errors
    # max_digits=10 → up to 10 total digits (e.g., 99999999.99)
    # decimal_places=2 → 2 digits after the decimal point
    amount = models.DecimalField(max_digits=10, decimal_places=2)

    # CharField: Short text with a max length
    # e.g., "Food", "Rent", "Salary", "Entertainment"
    category = models.CharField(max_length=100)

    # choices= restricts values + Django validates them automatically
    # default=EXPENSE → if not specified, defaults to 'expense'
    type = models.CharField(
        max_length=10,
        choices=TRANSACTION_TYPE_CHOICES,
        default=EXPENSE
    )

    # TextField: Long text with no length limit (optional)
    # blank=True → the field can be left empty in forms/serializers
    description = models.TextField(blank=True)

    # DateField: Stores a date (YYYY-MM-DD), no time component
    # default=today means if not specified, uses today's date
    date = models.DateField()

    # auto_now_add=True → automatically sets to current datetime when record is created
    # Useful for audit trails — "when was this record created?"
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        # Default ordering: newest transactions first (-date = descending)
        # This affects queryset order when you do Transaction.objects.all()
        ordering = ['-date', '-created_at']

    def __str__(self):
        """
        Human-readable string representation.
        Used in Django admin and shell: print(transaction) shows this.
        """
        return f"{self.user.username} - {self.type} - {self.amount} ({self.date})"
