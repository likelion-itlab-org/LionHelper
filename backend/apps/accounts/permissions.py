"""
권한 레벨별 DRF 커스텀 권한 클래스.
BasePermission을 상속받아 선언적으로 적용합니다.
"""

from rest_framework import permissions


class IsMasterOrReadOnly(permissions.BasePermission):
    """Master(9999) 이상만 쓰기, 그 외는 읽기만."""

    def has_permission(self, request, view):
        if request.method in permissions.SAFE_METHODS:
            return True
        return (
            request.user.is_authenticated
            and request.user.role_level >= 9999
        )


class IsAdminOrReadOnly(permissions.BasePermission):
    """Admin(8888) 이상만 쓰기, 그 외는 읽기만."""

    def has_permission(self, request, view):
        if request.method in permissions.SAFE_METHODS:
            return True
        return (
            request.user.is_authenticated
            and request.user.role_level >= 8888
        )


class IsManagerOrReadOnly(permissions.BasePermission):
    """Manager(7777) 이상만 쓰기, 그 외는 읽기만."""

    def has_permission(self, request, view):
        if request.method in permissions.SAFE_METHODS:
            return True
        return (
            request.user.is_authenticated
            and request.user.role_level >= 7777
        )


class IsLecturerOrReadOnly(permissions.BasePermission):
    """Lecturer(6666) 이상만 쓰기, 그 외는 읽기만."""

    def has_permission(self, request, view):
        if request.method in permissions.SAFE_METHODS:
            return True
        return (
            request.user.is_authenticated
            and request.user.role_level >= 6666
        )


class IsInstructorOrReadOnly(permissions.BasePermission):
    """Instructor(5555) 이상만 쓰기, 그 외는 읽기만."""

    def has_permission(self, request, view):
        if request.method in permissions.SAFE_METHODS:
            return True
        return (
            request.user.is_authenticated
            and request.user.role_level >= 5555
        )


class IsUserOrReadOnly(permissions.BasePermission):
    """User(3333) 이상만 쓰기, 그 외는 읽기만."""

    def has_permission(self, request, view):
        if request.method in permissions.SAFE_METHODS:
            return True
        return (
            request.user.is_authenticated
            and request.user.role_level >= 3333
        )


class IsAdminOrHigher(permissions.BasePermission):
    """Admin(8888) 이상만 접근 (읽기/쓰기 모두)."""

    def has_permission(self, request, view):
        return (
            request.user.is_authenticated
            and request.user.role_level >= 8888
        )


class IsManagerOrHigher(permissions.BasePermission):
    """Manager(7777) 이상만 접근."""

    def has_permission(self, request, view):
        return (
            request.user.is_authenticated
            and request.user.role_level >= 7777
        )


class IsLecturerOrHigher(permissions.BasePermission):
    """Lecturer(6666) 이상만 접근."""

    def has_permission(self, request, view):
        return (
            request.user.is_authenticated
            and request.user.role_level >= 6666
        )
