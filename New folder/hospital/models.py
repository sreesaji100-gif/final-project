from django.db import models
from django.contrib.auth.models import User


# -------------------- DEPARTMENT CHOICES --------------------
DEPARTMENTS = [
    ('Cardiologist', 'Cardiologist'),
    ('Dermatologists', 'Dermatologists'),
    ('Emergency Medicine Specialists', 'Emergency Medicine Specialists'),
    ('Allergists/Immunologists', 'Allergists/Immunologists'),
    ('Anesthesiologists', 'Anesthesiologists'),
    ('Colon and Rectal Surgeons', 'Colon and Rectal Surgeons'),
]

# -------------------- DOCTOR MODEL --------------------
class Doctor(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    profile_pic = models.ImageField(upload_to='profile_pic/DoctorProfilePic/', null=True, blank=True)
    address = models.CharField(max_length=100)
    mobile = models.CharField(max_length=20, null=True, blank=True)
    department = models.CharField(max_length=50, choices=DEPARTMENTS, default='Cardiologist')
    status = models.BooleanField(default=False)

    @property
    def get_name(self):
        return f"{self.user.first_name} {self.user.last_name}"

    @property
    def get_id(self):
        return self.user.id

    def __str__(self):
        return f"{self.user.first_name} ({self.department})"


# -------------------- PATIENT MODEL --------------------
class Patient(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    profile_pic = models.ImageField(upload_to='profile_pic/PatientProfilePic/', null=True, blank=True)
    address = models.CharField(max_length=100)
    mobile = models.CharField(max_length=20)
    symptoms = models.CharField(max_length=100)
    assignedDoctorId = models.PositiveIntegerField(null=True, blank=True)
    admitDate = models.DateField(auto_now_add=True)
    status = models.BooleanField(default=False)

    @property
    def get_name(self):
        return f"{self.user.first_name} {self.user.last_name}"

    @property
    def get_id(self):
        return self.user.id

    def __str__(self):
        return f"{self.user.first_name} ({self.symptoms})"


# -------------------- APPOINTMENT MODEL --------------------
class Appointment(models.Model):
    patientId = models.PositiveIntegerField(null=True, blank=True)
    doctorId = models.PositiveIntegerField(null=True, blank=True)
    patientName = models.CharField(max_length=40, null=True, blank=True)
    doctorName = models.CharField(max_length=40, null=True, blank=True)
    appointmentDate = models.DateField(auto_now_add=True)
    description = models.TextField(max_length=500)
    status = models.BooleanField(default=False)

    def __str__(self):
        return f"Appointment: {self.patientName} with {self.doctorName}"


# -------------------- PATIENT DISCHARGE DETAILS --------------------
class PatientDischargeDetails(models.Model):
    patientId = models.PositiveIntegerField(null=True, blank=True)
    patientName = models.CharField(max_length=40)
    assignedDoctorName = models.CharField(max_length=40)
    address = models.CharField(max_length=100)
    mobile = models.CharField(max_length=20, null=True, blank=True)
    symptoms = models.CharField(max_length=100, null=True, blank=True)

    admitDate = models.DateField()
    releaseDate = models.DateField()
    daySpent = models.PositiveIntegerField()

    roomCharge = models.PositiveIntegerField()
    medicineCost = models.PositiveIntegerField()
    doctorFee = models.PositiveIntegerField()
    OtherCharge = models.PositiveIntegerField()
    total = models.PositiveIntegerField()

    def __str__(self):
        return f"Discharge: {self.patientName} ({self.assignedDoctorName})"


# -------------------- PAYMENT MODEL --------------------
class Payment(models.Model):
    patient = models.ForeignKey(User, on_delete=models.CASCADE)
    amount = models.FloatField()
    order_id = models.CharField(max_length=100)
    payment_id = models.CharField(max_length=100, null=True, blank=True)
    status = models.CharField(max_length=20, default="Pending")  # Pending, Completed, Failed
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.patient.username} - {self.status}"