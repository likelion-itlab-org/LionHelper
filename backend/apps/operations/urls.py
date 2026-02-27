from django.urls import re_path

from .views import (
    ChecklistListView,
    ChecklistSubmitView,
    StatsManagersView,
    StatsOverallView,
    UncheckedReasonViewSet,
)

urlpatterns = [
    # /api/v1/checklists
    re_path(r"^checklists/?$", ChecklistListView.as_view(), name="checklists"),
    # /api/v1/checklists/submit
    re_path(
        r"^checklists/submit/?$",
        ChecklistSubmitView.as_view(),
        name="checklists-submit",
    ),
    # /api/v1/unchecked/reasons
    re_path(
        r"^unchecked/reasons/?$",
        UncheckedReasonViewSet.as_view({"get": "list", "post": "create"}),
        name="unchecked-reasons",
    ),
    # /api/v1/unchecked/reasons/{id} (스펙: PATCH)
    re_path(
        r"^unchecked/reasons/(?P<pk>[0-9]+)/?$",
        UncheckedReasonViewSet.as_view({"patch": "partial_update"}),
        name="unchecked-reason-detail",
    ),
    # /api/v1/stats/overall
    re_path(r"^stats/overall/?$", StatsOverallView.as_view(), name="stats-overall"),
    # /api/v1/stats/managers
    re_path(r"^stats/managers/?$", StatsManagersView.as_view(), name="stats-managers"),
]
