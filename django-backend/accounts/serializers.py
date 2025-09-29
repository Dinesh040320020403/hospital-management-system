from rest_framework import serializers
from django.contrib.auth import authenticate
from rest_framework_simplejwt.tokens import RefreshToken
from .models import User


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





