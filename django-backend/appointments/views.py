from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.db.models import Q
from .models import Appointment
from .serializers import AppointmentSerializer


class IsAdmin(permissions.BasePermission):
	def has_permission(self, request, view):
		return bool(request.user and request.user.is_authenticated and getattr(request.user, 'user_type', '') == 'admin')


class IsPatient(permissions.BasePermission):
	def has_permission(self, request, view):
		return bool(request.user and request.user.is_authenticated and getattr(request.user, 'user_type', '') == 'patient')


class AppointmentViewSet(viewsets.ModelViewSet):
	serializer_class = AppointmentSerializer
	permission_classes = [permissions.AllowAny]  # Allow public appointment booking

	def get_queryset(self):
		# If user is admin, show all appointments
		if self.request.user.is_authenticated and getattr(self.request.user, 'user_type', '') == 'admin':
			return Appointment.objects.all().order_by('-created_at')
		# If user is patient, show only their appointments
		elif self.request.user.is_authenticated and getattr(self.request.user, 'user_type', '') == 'patient':
			return Appointment.objects.filter(patient_user=self.request.user).order_by('-created_at')
		# For public booking, return empty queryset (only allow creation)
		else:
			return Appointment.objects.none()

	def get_permissions(self):
		"""
		Instantiates and returns the list of permissions that this view requires.
		"""
		if self.action == 'create':
			permission_classes = [permissions.AllowAny]  # Allow public booking
		elif self.action in ['update', 'partial_update', 'destroy']:
			permission_classes = [permissions.IsAuthenticated, IsAdmin]
		else:
			permission_classes = [permissions.IsAuthenticated]
		return [permission() for permission in permission_classes]

	@action(detail=True, methods=['post'], permission_classes=[IsAdmin])
	def assign_doctor(self, request, pk=None):
		"""Assign a doctor to an appointment"""
		appointment = self.get_object()
		doctor_id = request.data.get('doctor_id')
		
		if not doctor_id:
			return Response({'error': 'Doctor ID is required'}, status=status.HTTP_400_BAD_REQUEST)
		
		try:
			from accounts.models import User
			doctor = User.objects.get(id=doctor_id, user_type='doctor')
			appointment.assigned_doctor = doctor
			appointment.status = 'confirmed'
			appointment.save()
			
			serializer = self.get_serializer(appointment)
			return Response(serializer.data)
		except User.DoesNotExist:
			return Response({'error': 'Doctor not found'}, status=status.HTTP_404_NOT_FOUND)

	@action(detail=True, methods=['post'], permission_classes=[IsAdmin])
	def update_status(self, request, pk=None):
		"""Update appointment status"""
		appointment = self.get_object()
		new_status = request.data.get('status')
		
		if new_status not in dict(Appointment.STATUS_CHOICES):
			return Response({'error': 'Invalid status'}, status=status.HTTP_400_BAD_REQUEST)
		
		appointment.status = new_status
		appointment.save()
		
		serializer = self.get_serializer(appointment)
		return Response(serializer.data)




