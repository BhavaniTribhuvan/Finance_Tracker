"""
transactions/views.py
======================
Purpose: Handle all CRUD operations for transactions.

Why ModelViewSet?
  Writing separate views for list, create, update, delete is repetitive.
  ModelViewSet inherits from ALL these mixins automatically:
    - ListModelMixin    → GET /transactions/ (list all)
    - CreateModelMixin  → POST /transactions/ (create one)
    - RetrieveModelMixin→ GET /transactions/{id}/ (get one)
    - UpdateModelMixin  → PUT /transactions/{id}/ (update one)
    - DestroyModelMixin → DELETE /transactions/{id}/ (delete one)

  Combined with a Router (in urls.py), this generates ALL endpoints
  with just one class!

Interview Question:
  Q: "What is get_queryset() and why override it?"
  A: "get_queryset() returns the list of objects for the view.
      We override it to filter by request.user — so each user
      only sees THEIR OWN transactions. Without this, User A
      could see User B's financial data — a data leak!"

  Q: "What is perform_create() and why override it?"
  A: "perform_create() is called when POST /transactions/ is hit.
      We override it to inject request.user into the transaction
      being saved — so the user can't fake who owns it."
"""

from rest_framework import viewsets, permissions
from .models import Transaction
from .serializers import TransactionSerializer


class TransactionViewSet(viewsets.ModelViewSet):
    """
    ViewSet for Transaction CRUD operations.

    Automatically provides:
      GET    /api/transactions/       → list()     → all user's transactions
      POST   /api/transactions/       → create()   → new transaction
      GET    /api/transactions/{id}/  → retrieve() → single transaction
      PUT    /api/transactions/{id}/  → update()   → full update
      PATCH  /api/transactions/{id}/  → partial_update() → partial update
      DELETE /api/transactions/{id}/  → destroy()  → delete transaction
    """

    # Which serializer class to use for this ViewSet
    serializer_class = TransactionSerializer

    # Require JWT authentication for ALL endpoints in this ViewSet
    # This overrides the global default too (but they're the same here)
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        """
        Return ONLY the transactions belonging to the currently logged-in user.

        Why this is critical for security:
          Without filtering, Transaction.objects.all() would return
          EVERY transaction from EVERY user.
          e.g., User A could do GET /api/transactions/ and see User B's data!

        request.user → automatically populated from the JWT token by DRF
        filter(user=request.user) → SQL: WHERE user_id = <current_user_id>
        """
        return Transaction.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        """
        Called when POST /api/transactions/ is processed.

        Why override?
          The 'user' field is read_only in the serializer (client can't set it).
          But the database requires it — every transaction needs an owner.
          So we inject request.user here before saving to the database.

          serializer.save(user=self.request.user):
            → Calls Transaction.objects.create(user=request.user, ...other fields)
        """
        # Inject the authenticated user before saving
        # This ensures the transaction is always linked to the correct user
        serializer.save(user=self.request.user)

    def get_object(self):
        """
        Called when accessing a single object (GET/PUT/DELETE /api/transactions/{id}/).

        By default, DRF fetches by primary key from ALL transactions.
        But get_queryset() already filters by user, so get_object()
        will correctly raise 404 if the user tries to access another
        user's transaction ID.

        This gives us object-level permission automatically!
        User A cannot access /api/transactions/5/ if transaction 5 belongs to User B.
        """
        # Call parent's get_object() which uses get_queryset() internally
        return super().get_object()
