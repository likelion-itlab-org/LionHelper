from django.contrib import admin
from .models import ChecklistItem, ChecklistLog, UncheckedReason


@admin.register(ChecklistItem)
class ChecklistItemAdmin(admin.ModelAdmin):
    list_display = ("task_name", "frequency_type", "stage_type", "target_role")


@admin.register(ChecklistLog)
class ChecklistLogAdmin(admin.ModelAdmin):
    list_display = ("item", "course", "user", "is_checked", "performed_at")


@admin.register(UncheckedReason)
class UncheckedReasonAdmin(admin.ModelAdmin):
    list_display = ("course", "item", "deadline", "resolved")
