from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User

@admin.register(User)
class CustomUserAdmin(UserAdmin):
    list_display = ('username', 'email', 'is_staff', 'is_recruiter')
    list_filter = ('is_staff', 'is_recruiter', 'is_active')
    fieldsets = UserAdmin.fieldsets + (
        ('Recruiter Info', {'fields': ('is_recruiter',)}),
    )
