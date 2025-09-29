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





