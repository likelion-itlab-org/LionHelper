from django.contrib import admin
from .models import Course, TraineeIssue


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ("course_name", "dept", "start_date", "end_date", "manager")


@admin.register(TraineeIssue)
class TraineeIssueAdmin(admin.ModelAdmin):
    list_display = ("course", "trainee_name", "created_by", "created_at")
