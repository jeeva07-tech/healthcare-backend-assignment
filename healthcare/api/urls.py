from django.urls import path

from .views import (
    RegisterView,
    LoginView,
    PatientListCreateView,
    PatientDetailView,
    DoctorListCreateView,
    DoctorDetailView,
    MappingListCreateView,
    MappingDetailView,
)


urlpatterns = [

    # Authentication

    path(
        "auth/register/",
        RegisterView.as_view(),
        name="register",
    ),

    path(
        "auth/login/",
        LoginView.as_view(),
        name="login",
    ),


    # Patients

    path(
        "patients/",
        PatientListCreateView.as_view(),
        name="patients",
    ),

    path(
        "patients/<int:pk>/",
        PatientDetailView.as_view(),
        name="patient-detail",
    ),


    
    # Doctors

    path(
        "doctors/",
        DoctorListCreateView.as_view(),
        name="doctors",
    ),

    path(
        "doctors/<int:pk>/",
        DoctorDetailView.as_view(),
        name="doctor-detail",
    ),


    # Patient-Doctor Mapping
    

    path(
        "mappings/",
        MappingListCreateView.as_view(),
        name="mappings",
    ),

    path(
        "mappings/<int:pk>/",
        MappingDetailView.as_view(),
        name="mapping-detail",
    ),
]