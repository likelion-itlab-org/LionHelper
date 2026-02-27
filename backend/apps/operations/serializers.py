from rest_framework import serializers

from .models import ChecklistItem, ChecklistLog, UncheckedReason


class ChecklistItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = ChecklistItem
        fields = (
            "id",
            "task_name",
            "frequency_type",
            "stage_type",
            "target_role",
        )


class ChecklistLogSerializer(serializers.ModelSerializer):
    class Meta:
        model = ChecklistLog
        fields = (
            "id",
            "item",
            "course",
            "user",
            "is_checked",
            "performed_at",
        )
        read_only_fields = ("user", "performed_at")


class UncheckedReasonSerializer(serializers.ModelSerializer):
    """미체크 사유. C/R/U만 허용(삭제는 ViewSet에서 비활성화)."""

    class Meta:
        model = UncheckedReason
        fields = (
            "id",
            "course",
            "item",
            "description",
            "action_plan",
            "deadline",
            "resolved",
            "created_at",
            "updated_at",
        )
        read_only_fields = ("created_at", "updated_at")
