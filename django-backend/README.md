## Django Backend (Auth API)

Quickstart

1) Create virtualenv and install deps
```bash
python -m venv .venv
. .venv/Scripts/Activate.ps1
pip install -r requirements.txt
```

2) Create project and app
```bash
django-admin startproject server .
python manage.py startapp accounts
```

3) Settings (server/settings.py)
```python
INSTALLED_APPS += [
    'rest_framework',
    'corsheaders',
    'accounts',
]
MIDDLEWARE = ['corsheaders.middleware.CorsMiddleware', *MIDDLEWARE]
CORS_ALLOWED_ORIGINS = [
    'http://localhost:5173',
    'http://localhost:3000',
]
REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES': (
        'rest_framework_simplejwt.authentication.JWTAuthentication',
    ),
}
AUTH_USER_MODEL = 'accounts.User'
```

4) URLs (server/urls.py)
```python
from django.urls import path, include
urlpatterns = [
    path('api/', include('accounts.urls')),
]
```

5) accounts/models.py
```python
from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    USER_TYPES = (
        ('patient', 'Patient'),
        ('doctor', 'Doctor'),
        ('admin', 'Admin'),
    )
    user_type = models.CharField(max_length=20, choices=USER_TYPES, default='patient')
```

6) accounts/serializers.py
```python
from rest_framework import serializers
from django.contrib.auth import authenticate
from .models import User
from rest_framework_simplejwt.tokens import RefreshToken

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ('username', 'email', 'password', 'user_type')

    def create(self, validated_data):
        user = User(
            username=validated_data['username'],
            email=validated_data['email'],
            user_type=validated_data.get('user_type', 'patient'),
        )
        user.set_password(validated_data['password'])
        user.save()
        return user

class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, attrs):
        user = authenticate(username=attrs['username'], password=attrs['password'])
        if not user:
            raise serializers.ValidationError('Invalid credentials')
        refresh = RefreshToken.for_user(user)
        return {
            'token': str(refresh.access_token),
            'user': {
                'email': user.email,
                'user_type': user.user_type,
            }
        }
```

7) accounts/views.py
```python
from rest_framework import generics, permissions, response, status
from .serializers import RegisterSerializer, LoginSerializer

class RegisterView(generics.CreateAPIView):
    serializer_class = RegisterSerializer
    permission_classes = [permissions.AllowAny]

class LoginView(generics.GenericAPIView):
    serializer_class = LoginSerializer
    permission_classes = [permissions.AllowAny]

    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        return response.Response(serializer.validated_data, status=status.HTTP_200_OK)
```

8) accounts/urls.py
```python
from django.urls import path
from .views import RegisterView, LoginView

urlpatterns = [
    path('auth/register/', RegisterView.as_view()),
    path('auth/login/', LoginView.as_view()),
]
```

9) Migrate and run
```bash
python manage.py makemigrations
python manage.py migrate
python manage.py runserver 8000
```

This exposes the endpoints your frontend expects: `POST /api/auth/login/` and `POST /api/auth/register/` returning `{ token, user: { email, user_type } }`.




