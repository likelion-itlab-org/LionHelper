from django.contrib import admin
from .models import Notice, NoticeFile, NoticeLink, NoticeRead


class NoticeFileInline(admin.TabularInline):
    model = NoticeFile
    extra = 0


class NoticeLinkInline(admin.TabularInline):
    model = NoticeLink
    extra = 0


@admin.register(Notice)
class NoticeAdmin(admin.ModelAdmin):
    list_display = ("title", "team_name", "author", "created_at")
    inlines = (NoticeFileInline, NoticeLinkInline)


@admin.register(NoticeRead)
class NoticeReadAdmin(admin.ModelAdmin):
    list_display = ("notice", "user", "read_at")
