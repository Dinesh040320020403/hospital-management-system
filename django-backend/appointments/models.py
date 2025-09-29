from django.db import models
from django.conf import settings


class Appointment(models.Model):
	STATUS_CHOICES = [
		('pending', 'Pending'),
		('confirmed', 'Confirmed'),
		('cancelled', 'Cancelled'),
		('completed', 'Completed'),
	]
	
	# Patient information
	patient_name = models.CharField(max_length=255)
	patient_email = models.EmailField()
	patient_phone = models.CharField(max_length=20)
	patient_address = models.TextField()
	
	# Appointment details
	department = models.CharField(max_length=100)
	preferred_doctor = models.CharField(max_length=255, blank=True)
	assigned_doctor = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True, related_name='assigned_appointments')
	preferred_date = models.DateField()
	preferred_time = models.CharField(max_length=20)
	symptoms = models.TextField()
	emergency_contact = models.CharField(max_length=20, blank=True)
	
	# Status and tracking
	status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
	created_at = models.DateTimeField(auto_now_add=True)
	updated_at = models.DateTimeField(auto_now=True)
	
	# Optional: Link to authenticated user if they have an account
	patient_user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True, related_name='appointments')

	def __str__(self) -> str:
		return f"{self.patient_name} - {self.department} on {self.preferred_date} {self.preferred_time}"




