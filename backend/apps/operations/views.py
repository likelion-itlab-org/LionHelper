from datetime import date

from django.db.models import Count, Q
from django.utils import timezone
from rest_framework import mixins, status, viewsets
from rest_framework.exceptions import MethodNotAllowed, ValidationError
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.accounts.permissions import (
    IsAdminOrHigher,
    IsInstructorOrHigher,
    IsManagerOrHigher,
)
from apps.curriculum.models import Course

from .models import ChecklistItem, ChecklistLog, UncheckedReason
from .serializers import (
    ChecklistItemSerializer,
    ChecklistLogSerializer,
    UncheckedReasonSerializer,
)


class ChecklistItemViewSet(viewsets.ModelViewSet):
    """체크리스트 항목 CRUD. Manager 이상."""

    queryset = ChecklistItem.objects.all()
    serializer_class = ChecklistItemSerializer
    permission_classes = [IsManagerOrHigher]


class ChecklistLogViewSet(viewsets.ModelViewSet):
    """체크리스트 수행 로그. user는 요청 사용자로 자동 설정."""

    serializer_class = ChecklistLogSerializer
    permission_classes = [IsManagerOrHigher]

    def get_queryset(self):
        return ChecklistLog.objects.select_related("item", "course", "user")

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class UncheckedReasonViewSet(
    mixins.CreateModelMixin,
    mixins.ListModelMixin,
    mixins.UpdateModelMixin,
    viewsets.GenericViewSet,
):
    """미체크 사유 C/R/U만 (삭제 불가)."""

    serializer_class = UncheckedReasonSerializer
    permission_classes = [IsManagerOrHigher]

    def get_queryset(self):
        return UncheckedReason.objects.select_related("course", "item")


class ChecklistListView(APIView):
    """
    GET /api/v1/checklists
    Instructor+ (보조강사 포함) 체크리스트 항목 조회.
    """

    permission_classes = [IsInstructorOrHigher]

    def get(self, request):
        qs = ChecklistItem.objects.all().order_by("id")

        # 요청 사용자가 수행 대상인 항목만
        role_level = getattr(request.user, "role_level", 0)
        qs = qs.filter(target_role__lte=role_level)

        frequency_type = request.query_params.get("frequency_type")
        stage_type = request.query_params.get("stage_type")
        if frequency_type:
            qs = qs.filter(frequency_type=frequency_type)
        if stage_type:
            qs = qs.filter(stage_type=stage_type)

        return Response(ChecklistItemSerializer(qs, many=True).data)


class ChecklistSubmitView(APIView):
    """
    POST /api/v1/checklists/submit
    Instructor+ 체크리스트 수행 기록 저장.

    허용 포맷:
    - 단건: { "item": 1, "course": 1, "is_checked": true }
    - 다건: { "logs": [ {..}, {..} ] } 또는 [ {..}, {..} ]
    """

    permission_classes = [IsInstructorOrHigher]

    def post(self, request):
        payload = request.data
        if isinstance(payload, list):
            logs_data = payload
            many = True
        elif isinstance(payload, dict) and isinstance(payload.get("logs"), list):
            logs_data = payload["logs"]
            many = True
        elif isinstance(payload, dict):
            logs_data = payload
            many = False
        else:
            raise ValidationError("요청 바디 형식이 올바르지 않습니다.")

        serializer = ChecklistLogSerializer(data=logs_data, many=many)
        serializer.is_valid(raise_exception=True)
        serializer.save(user=request.user)

        return Response(serializer.data, status=status.HTTP_201_CREATED)


class StatsOverallView(APIView):
    """
    GET /api/v1/stats/overall
    Admin+ 종합 업무 현황(과정별/부서별) 요약.
    """

    permission_classes = [IsAdminOrHigher]

    def get(self, request):
        today = timezone.localdate()

        courses = Course.objects.select_related("manager").all().order_by("id")
        result = []

        for c in courses:
            logs_today = ChecklistLog.objects.filter(course=c, performed_at__date=today)
            total_today = logs_today.count()
            checked_today = logs_today.filter(is_checked=True).count()

            logs_all = ChecklistLog.objects.filter(course=c)
            total_all = logs_all.count()
            checked_all = logs_all.filter(is_checked=True).count()

            result.append(
                {
                    "course_id": c.id,
                    "course_name": c.course_name,
                    "dept": c.dept,
                    "manager_id": c.manager_id,
                    "manager_name": getattr(c.manager, "username", None),
                    "today": {
                        "date": today,
                        "total": total_today,
                        "checked": checked_today,
                        "check_rate": (checked_today / total_today) if total_today else 0.0,
                    },
                    "cumulative": {
                        "total": total_all,
                        "checked": checked_all,
                        "check_rate": (checked_all / total_all) if total_all else 0.0,
                    },
                }
            )

        return Response({"courses": result})


class StatsManagersView(APIView):
    """
    GET /api/v1/stats/managers
    Admin+ 매니저별 수행도(담당 과정 기반) 요약.
    """

    permission_classes = [IsAdminOrHigher]

    def get(self, request):
        today = timezone.localdate()

        courses = Course.objects.select_related("manager").all()
        manager_ids = sorted({c.manager_id for c in courses if c.manager_id})

        out = []
        for mid in manager_ids:
            manager_courses = [c for c in courses if c.manager_id == mid]
            course_ids = [c.id for c in manager_courses]

            logs_today = ChecklistLog.objects.filter(course_id__in=course_ids, performed_at__date=today)
            total_today = logs_today.count()
            checked_today = logs_today.filter(is_checked=True).count()

            logs_all = ChecklistLog.objects.filter(course_id__in=course_ids)
            total_all = logs_all.count()
            checked_all = logs_all.filter(is_checked=True).count()

            manager_name = getattr(manager_courses[0].manager, "username", None) if manager_courses else None

            out.append(
                {
                    "manager_id": mid,
                    "manager_name": manager_name,
                    "course_count": len(manager_courses),
                    "today": {
                        "date": today,
                        "total": total_today,
                        "checked": checked_today,
                        "check_rate": (checked_today / total_today) if total_today else 0.0,
                    },
                    "cumulative": {
                        "total": total_all,
                        "checked": checked_all,
                        "check_rate": (checked_all / total_all) if total_all else 0.0,
                    },
                }
            )

        return Response({"managers": out})
