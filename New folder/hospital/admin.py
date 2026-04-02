from django.contrib import admin
from .models import Doctor, Patient, Appointment, PatientDischargeDetails

# -------------------- DOCTOR ADMIN --------------------
@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ('get_name', 'department', 'mobile', 'status')  # Columns to display
    list_filter = ('department', 'status')  # Sidebar filters
    search_fields = ('user__first_name', 'user__last_name', 'mobile')  # Search box

# -------------------- PATIENT ADMIN --------------------
@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ('get_name', 'assignedDoctorId', 'admitDate', 'status')
    list_filter = ('status',)
    search_fields = ('user__first_name', 'user__last_name', 'mobile', 'symptoms')

# -------------------- APPOINTMENT ADMIN --------------------
@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ('patientName', 'doctorName', 'appointmentDate', 'status')
    list_filter = ('status',)
    search_fields = ('patientName', 'doctorName', 'description')

# -------------------- PATIENT DISCHARGE DETAILS ADMIN --------------------
@admin.register(PatientDischargeDetails)
class PatientDischargeDetailsAdmin(admin.ModelAdmin):
    list_display = ('patientName', 'assignedDoctorName', 'admitDate', 'releaseDate', 'total')
    search_fields = ('patientName', 'assignedDoctorName')
    list_filter = ('admitDate', 'releaseDate')