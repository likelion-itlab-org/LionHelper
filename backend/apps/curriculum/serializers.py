from rest_framework import serializers

from .models import Course, TraineeIssue


class CourseSerializer(serializers.ModelSerializer):
    """교육 과정. manager는 읽기 전용 표시."""

    manager_name = serializers.CharField(source="manager.username", read_only=True)

    class Meta:
        model = Course
        fields = (
            "id",
            "course_name",
            "start_date",
            "end_date",
            "dept",
            "manager",
            "manager_name",
            "created_at",
            "updated_at",
        )
        read_only_fields = ("created_at", "updated_at")


class TraineeIssueSerializer(serializers.ModelSerializer):
    """훈련생 이슈. created_by ReadOnly, 삭제는 ViewSet에서 비활성화."""

    created_by_name = serializers.CharField(source="created_by.username", read_only=True)

    class Meta:
        model = TraineeIssue
        fields = (
            "id",
            "course",
            "trainee_name",
            "content",
            "created_by",
            "created_by_name",
            "created_at",
            "updated_at",
        )
        read_only_fields = ("created_by", "created_at", "updated_at")
