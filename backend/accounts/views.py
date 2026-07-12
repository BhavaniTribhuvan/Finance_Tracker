"""
accounts/views.py
==================
Purpose: Handle HTTP requests for user registration.

How it works:
  1. A POST request arrives at /api/register/
  2. RegisterView receives it
  3. It passes the request data to RegisterSerializer
  4. Serializer validates (required fields? unique username? password length?)
  5. If valid → creates user → returns 201 Created with user data
  6. If invalid → returns 400 Bad Request with error details

Why APIView instead of a function?
  APIView is a DRF class that adds:
    - Automatic content negotiation (JSON parsing)
    - Built-in authentication/permission checking
    - Proper HTTP method handling (get, post, put, delete)
  
Interview Question:
  Q: "What's the difference between APIView, GenericAPIView, and ViewSets?"
  A: APIView = full manual control (write everything yourself)
     GenericAPIView = adds mixins for common patterns (list, create, retrieve)
     ViewSet = most abstracted, auto-generates CRUD with routers
     
     We use APIView for register (simple, one endpoint).
     We'll use ModelViewSet for transactions (full CRUD, cleaner).
"""

from rest_framework.views import APIView           # Base class for class-based API views
from rest_framework.response import Response       # DRF's smart JSON response
from rest_framework import status                  # HTTP status code constants
from rest_framework.permissions import AllowAny    # Override global IsAuthenticated setting

from .serializers import RegisterSerializer, UserSerializer


class RegisterView(APIView):
    """
    POST /api/register/
    
    Handles new user registration.
    
    Expected request body (JSON):
    {
        "username": "john_doe",
        "email": "john@example.com",
        "password": "securepass123"
    }
    
    Success response (201 Created):
    {
        "message": "User created successfully",
        "user": {
            "id": 1,
            "username": "john_doe",
            "email": "john@example.com"
        }
    }
    
    Error response (400 Bad Request):
    {
        "username": ["A user with that username already exists."]
    }
    """

    # Override the global permission: anyone can register (no token needed!)
    # Without this, the global IsAuthenticated would block unauthenticated users
    # from even registering — which would be a chicken-and-egg problem!
    permission_classes = [AllowAny]

    def post(self, request):
        """
        Handle POST requests to /api/register/
        
        request.data → the parsed JSON body from the client
        """

        # Step 1: Pass the incoming JSON data to the serializer
        # The serializer will validate all fields against its rules
        serializer = RegisterSerializer(data=request.data)

        # Step 2: Check if the data is valid
        # is_valid() runs all validators:
        #   - Are required fields present?
        #   - Is username unique?
        #   - Is password at least 8 characters?
        # raise_exception=True → automatically returns 400 if invalid
        # (saves us from writing an if/else manually)
        if serializer.is_valid():
            # Step 3: Save the user to the database
            # This calls our custom create() in the serializer
            # which uses create_user() to hash the password
            user = serializer.save()

            # Step 4: Return success response
            # UserSerializer converts the user object to JSON
            # We use it here (not RegisterSerializer) because
            # RegisterSerializer has write_only password — it won't include it
            # But UserSerializer is more explicit and clean
            return Response(
                {
                    'message': 'User created successfully',
                    'user': UserSerializer(user).data  # Converts user → JSON dict
                },
                status=status.HTTP_201_CREATED  # 201 = resource was created
            )

        # Step 5: If validation failed, return the errors
        # serializer.errors contains field-by-field error messages
        # e.g., {"username": ["A user with that username already exists."]}
        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST  # 400 = bad input from client
        )
