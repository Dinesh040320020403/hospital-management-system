#!/usr/bin/env python3
"""
Test script to verify appointment booking integration
"""
import requests
import json

# Test data for appointment booking
test_appointment = {
    "patient_name": "John Doe",
    "patient_email": "john.doe@example.com",
    "patient_phone": "123-456-7890",
    "patient_address": "123 Main St, City, State 12345",
    "department": "Cardiology",
    "preferred_doctor": "Dr. Smith",
    "preferred_date": "2024-01-20",
    "preferred_time": "10:00 AM",
    "symptoms": "Chest pain and shortness of breath",
    "emergency_contact": "987-654-3210",
    "status": "pending"
}

def test_appointment_booking():
    """Test appointment booking API"""
    try:
        # Test POST request to create appointment
        response = requests.post(
            'http://127.0.0.1:8080/api/appointments/',
            headers={'Content-Type': 'application/json'},
            data=json.dumps(test_appointment)
        )
        
        if response.status_code == 201:
            print("✅ Appointment booking successful!")
            print(f"Response: {response.json()}")
            return True
        else:
            print(f"❌ Appointment booking failed: {response.status_code}")
            print(f"Response: {response.text}")
            return False
            
    except requests.exceptions.ConnectionError:
        print("❌ Cannot connect to Django server. Make sure it's running on http://127.0.0.1:8000/")
        return False
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

def test_appointment_retrieval():
    """Test GET request to retrieve appointments"""
    try:
        response = requests.get('http://127.0.0.1:8080/api/appointments/')
        
        if response.status_code == 200:
            appointments = response.json()
            print(f"✅ Retrieved {len(appointments)} appointments")
            for apt in appointments:
                print(f"  - {apt['patient_name']} - {apt['department']} - {apt['status']}")
            return True
        else:
            print(f"❌ Failed to retrieve appointments: {response.status_code}")
            return False
            
    except requests.exceptions.ConnectionError:
        print("❌ Cannot connect to Django server")
        return False
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

if __name__ == "__main__":
    print("🧪 Testing Appointment Booking Integration")
    print("=" * 50)
    
    print("\n1. Testing appointment booking...")
    booking_success = test_appointment_booking()
    
    if booking_success:
        print("\n2. Testing appointment retrieval...")
        test_appointment_retrieval()
    
    print("\n" + "=" * 50)
    print("Test completed!")

