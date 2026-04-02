from django.urls import path
from hospital import views
from django.contrib.auth.views import LoginView, LogoutView
from django.conf import settings
from django.conf.urls.static import static
from hospital import views   

urlpatterns = [

    # ----------------- GENERAL -----------------
    path('', views.home_view, name='home'),
    path('aboutus/', views.aboutus_view, name='aboutus'),
    path('contactus/', views.contactus_view, name='contactus'),
    path('afterlogin/', views.afterlogin_view, name='afterlogin'),

    # ----------------- CLICK -----------------
    path('adminclick/', views.adminclick_view, name='adminclick'),
    path('doctorclick/', views.doctorclick_view, name='doctorclick'),
    path('patientclick/', views.patientclick_view, name='patientclick'),

    # ----------------- SIGNUP -----------------
    path('adminsignup/', views.admin_signup_view, name='adminsignup'),
    path('doctorsignup/', views.doctor_signup_view, name='doctorsignup'),
    path('patientsignup/', views.patient_signup_view, name='patientsignup'),

    # ----------------- LOGIN -----------------
    path('adminlogin/', LoginView.as_view(template_name='hospital/adminlogin.html'), name='adminlogin'),
    path('doctorlogin/', LoginView.as_view(template_name='hospital/doctorlogin.html'), name='doctorlogin'),
    path('patientlogin/', LoginView.as_view(template_name='hospital/patientlogin.html'), name='patientlogin'),
    path('logout/', LogoutView.as_view(next_page='/'), name='logout'),

    # ----------------- ADMIN -----------------
    path('admin-dashboard/', views.admin_dashboard_view, name='admin-dashboard'),

    path('admin-doctor/', views.admin_doctor_view, name='admin-doctor'),
    path('delete-doctor/<int:pk>/', views.delete_doctor_view, name='delete-doctor'),
    path('update-doctor/<int:pk>/', views.update_doctor_view, name='update-doctor'),
    path('approve-doctor/<int:pk>/', views.approve_doctor_view, name='approve-doctor'),

    path('admin-patient/', views.admin_patient_view, name='admin-patient'),
    path('delete-doctor/<int:pk>/', views.reject_doctor_view, name='delete-doctor'),
    path('update-patient/<int:pk>/', views.update_patient_view, name='update-patient'),
    path('approve-patient/<int:pk>/', views.approve_patient_view, name='approve-patient'),

    # ----------------- DOCTOR -----------------
    path('doctor-dashboard/', views.doctor_dashboard_view, name='doctor-dashboard'),

    # ----------------- PATIENT -----------------
    path('patient-dashboard/', views.patient_dashboard_view, name='patient-dashboard'),
    path('payment/<int:patient_id>/', views.patient_payment, name='payment'),
    path('payment-success/', views.payment_success, name='payment-success'),
]

# MEDIA FILES (ONLY FOR DEBUG)
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)