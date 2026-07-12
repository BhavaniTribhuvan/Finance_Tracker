"""
accounts/models.py
==================
Purpose: Define the User model for our application.

How it works:
Django provides a BUILT-IN User model with:
  - username, email, password (auto-hashed)
  - is_active, is_staff, is_superuser
  - date_joined, last_login
  - Helper methods: check_password(), set_password()

We do NOT need to create a custom User model for this project.
We just import and use Django's built-in one.

This file is intentionally simple — a common mistake beginners make
is creating a custom User model when the built-in one is perfectly fine.

Interview Note:
  Q: "When would you create a custom User model?"
  A: "When you need extra fields like phone number, avatar, or when
      you want to use email as the login field instead of username."
      If you ever need a custom User model, always set AUTH_USER_MODEL
      in settings.py BEFORE the first migration — changing it later
      is very difficult!
"""

# We use Django's built-in User model — no custom model needed here.
# The User model is already registered in django.contrib.auth
# and included via INSTALLED_APPS in settings.py

# If we needed a custom user model in the future, we'd do:
# from django.contrib.auth.models import AbstractUser
# class CustomUser(AbstractUser):
#     phone = models.CharField(max_length=15, blank=True)

# For now, models.py stays empty — Django handles the User for us.
