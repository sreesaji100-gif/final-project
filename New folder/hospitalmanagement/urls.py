"""
URL configuration for hospitalmanagement project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path,include
from hospital import views

urlpatterns = [
    # -------------------------------
    # HOME / CLICK PAGES
    # -------------------------------
    path('admin/', admin.site.urls),
    path('', views.home_view, name='home'),
    path('adminclick/', views.adminclick_view, name='adminclick'),
    path('doctorclick/', views.doctorclick_view, name='doctorclick'),
    path('patientclick/', views.patientclick_view, name='patientclick'),
    path('', include('hospital.urls')),

    # -------------------------------
    # SIGNUP / LOGIN
    # -------------------------------
    path('admin-signup/', views.admin_signup_view, name='admin-signup'),
    path('doctor-signup/', views.doctor_signup_view, name='doctor-signup'),
    path('patient-signup/', views.patient_signup_view, name='patient-signup'),
    path('afterlogin/', views.afterlogin_view, name='afterlogin'),

    # -------------------------------
    # ADMIN DASHBOARD
    # -------------------------------
    path('admin-dashboard/', views.admin_dashboard_view, name='admin-dashboard'),
    path('admin-doctor/', views.admin_doctor_view, name='admin-doctor'),
    path('admin-patient/', views.admin_patient_view, name='admin-patient'),

    # -------------------------------
    # STATIC PAGES
    # -------------------------------
    path('aboutus/', views.aboutus_view, name='aboutus'),
    path('contactus/', views.contactus_view, name='contactus'),
]