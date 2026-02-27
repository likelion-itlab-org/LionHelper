from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin

from .models import User


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    list_display = ("username", "email", "team_name", "role_level", "is_staff")
    list_filter = ("role_level", "is_staff", "is_superuser")
    fieldsets = BaseUserAdmin.fieldsets + (
        ("라이언헬퍼", {"fields": ("role_level", "team_name")}),
    )
    add_fieldsets = BaseUserAdmin.add_fieldsets + (
        ("라이언헬퍼", {"fields": ("role_level", "team_name")}),
    )
