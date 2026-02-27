from rest_framework import serializers

from .models import User


class UserSerializer(serializers.ModelSerializer):
    """사용자 목록/상세용. role_level, team_name 포함."""

    class Meta:
        model = User
        fields = (
            "id",
            "username",
            "email",
            "role_level",
            "team_name",
            "is_staff",
            "date_joined",
        )
        read_only_fields = fields
