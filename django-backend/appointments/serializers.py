from rest_framework import serializers
from .models import Appointment


class AppointmentSerializer(serializers.ModelSerializer):
	assigned_doctor_name = serializers.CharField(source='assigned_doctor.get_full_name', read_only=True)
	
	class Meta:
		model = Appointment
		fields = (
			'id', 'patient_name', 'patient_email', 'patient_phone', 'patient_address',
			'department', 'preferred_doctor', 'assigned_doctor', 'assigned_doctor_name',
			'preferred_date', 'preferred_time', 'symptoms', 'emergency_contact',
			'status', 'created_at', 'updated_at', 'patient_user'
		)
		read_only_fields = ('id', 'created_at', 'updated_at', 'assigned_doctor_name')




