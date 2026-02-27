from rest_framework import serializers

from .models import AttendanceLog


class AttendanceLogSerializer(serializers.ModelSerializer):
    class Meta:
        model = AttendanceLog
        fields = (
            "id",
            "user",
            "check_in_at",
            "check_out_at",
            "status",
        )
        read_only_fields = ("user",)
