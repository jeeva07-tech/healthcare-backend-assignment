from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, Patient, Doctor, PatientDoctorMapping

@admin.register(User)
class CustomUserAdmin(UserAdmin):
    ordering = ["id"]
    list_display = ["id", "email", "name", "is_active", "is_staff"]
    fieldsets = (
        (None, {"fields": ("email", "password")}),
        ("Personal info", {"fields": ("name",)}),
        ("Permissions", {"fields": ("is_active", "is_staff", "is_superuser", "groups", "user_permissions")}),
    )
    add_fieldsets = (
        (None, {"classes": ("wide",), "fields": ("email", "name", "password1", "password2", "is_staff", "is_superuser")}),
    )
    search_fields = ["email", "name"]

admin.site.register(Patient)
admin.site.register(Doctor)
admin.site.register(PatientDoctorMapping)
