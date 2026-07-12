"""
accounts/serializers.py
========================
Purpose: Convert User data between JSON (API) and Python objects (Django).

How it works:
  Serializer = a validator + converter.
  It does TWO things:
    1. INCOMING: Takes JSON from the request, validates it, creates/updates DB records
    2. OUTGOING: Takes a Django model instance, converts it to JSON for the response

  Think of a serializer like a form in traditional Django — but for APIs.

Interview Question:
  Q: "What's the difference between a Serializer and a ModelSerializer?"
  A: "Serializer is manual — you define every field yourself.
      ModelSerializer auto-generates fields from your Model definition,
      saving you from repeating yourself (DRY principle)."
"""

from django.contrib.auth.models import User  # Django's built-in User model
from rest_framework import serializers         # DRF's serializer base classes


class RegisterSerializer(serializers.ModelSerializer):
    """
    Serializer for user REGISTRATION.

    What it does:
    - Accepts: username, email, password from the request body
    - Validates: required fields, unique username, password strength
    - Creates: a new User in the database with a HASHED password

    Why write_only=True for password?
    - We NEVER want to return the password in any API response
    - write_only means: accept it as input, but never include in output
    """

    # Extra configuration for the password field:
    # write_only=True → never returned in responses (security!)
    # min_length=8    → custom validation: password must be 8+ chars
    # style={'input_type': 'password'} → renders as password field in DRF UI
    password = serializers.CharField(
        write_only=True,
        min_length=8,
        style={'input_type': 'password'}
    )

    class Meta:
        # Which model this serializer is based on
        model = User

        # Which fields to include in the serializer
        # 'id' → returned after creation so frontend knows the user's ID
        # 'username' → unique login identifier
        # 'email' → optional but good practice
        # 'password' → write_only (input only, never returned)
        fields = ['id', 'username', 'email', 'password']

    def create(self, validated_data):
        """
        Override the default create() method.

        Why override?
        By default, ModelSerializer.create() would store the password AS-IS (plain text).
        We MUST use User.objects.create_user() which:
          1. Hashes the password using PBKDF2 algorithm
          2. Sets is_active=True by default
          3. Handles the user creation securely

        validated_data: the cleaned data dict after validation passes
                        e.g., {'username': 'john', 'email': 'john@example.com', 'password': 'secret123'}
        """

        # create_user() is a Django helper that hashes the password for us
        # Never use User.objects.create() for users — it won't hash the password!
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data.get('email', ''),  # email is optional
            password=validated_data['password']      # will be hashed automatically
        )
        return user


class UserSerializer(serializers.ModelSerializer):
    """
    Serializer for reading/displaying User data.

    Used when we want to return user info in API responses.
    Notice: no password field here — we never expose passwords!

    This is used after registration to confirm the user was created.
    """

    class Meta:
        model = User
        # Only expose safe, non-sensitive fields
        fields = ['id', 'username', 'email']
