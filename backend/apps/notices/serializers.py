"""
공지사항 Serializer.
작성자/팀명은 ReadOnly, 생성 시 세션에서 자동 설정.
파일 최대 10개(개당 1GB, 확장자 제한), 링크 최대 10개(이름 2~50자).
"""

from django.conf import settings
from rest_framework import serializers

from .models import Notice, NoticeFile, NoticeLink, NoticeRead

# 공지 파일 제한
MAX_FILES_PER_NOTICE = 10
MAX_FILE_SIZE_BYTES = 1024 * 1024 * 1024  # 1GB
ALLOWED_EXTENSIONS = frozenset(
    {"pdf", "doc", "docx", "xls", "xlsx", "ppt", "pptx", "hwp", "jpg", "jpeg", "png", "gif", "zip"}
)


class NoticeFileSerializer(serializers.ModelSerializer):
    class Meta:
        model = NoticeFile
        fields = ("id", "file", "file_name", "ext")


class NoticeLinkSerializer(serializers.ModelSerializer):
    class Meta:
        model = NoticeLink
        fields = ("id", "link_name", "url")

    def validate_link_name(self, value):
        if not value or len(value) < 2 or len(value) > 50:
            raise serializers.ValidationError("링크 이름은 2~50자여야 합니다.")
        return value


class NoticeReadSerializer(serializers.ModelSerializer):
    class Meta:
        model = NoticeRead
        fields = ("id", "notice", "user", "read_at")
        read_only_fields = ("user", "read_at")


class NoticeListSerializer(serializers.ModelSerializer):
    """목록용: 작성자/팀명 ReadOnly, 중첩 파일·링크 개수만."""
    author_name = serializers.CharField(source="author.username", read_only=True)
    file_count = serializers.SerializerMethodField()
    link_count = serializers.SerializerMethodField()

    class Meta:
        model = Notice
        fields = (
            "id",
            "title",
            "content",
            "author",
            "author_name",
            "team_name",
            "types",
            "created_at",
            "file_count",
            "link_count",
        )
        read_only_fields = ("author", "team_name", "author_name")

    def get_file_count(self, obj):
        return getattr(obj, "_file_count", obj.files.count())

    def get_link_count(self, obj):
        return getattr(obj, "_link_count", obj.links.count())


class NoticeDetailSerializer(serializers.ModelSerializer):
    """상세용: 파일·링크 전체 포함, 작성자/팀명 ReadOnly."""
    author_name = serializers.CharField(source="author.username", read_only=True)
    files = NoticeFileSerializer(many=True, read_only=True)
    links = NoticeLinkSerializer(many=True, read_only=True)

    class Meta:
        model = Notice
        fields = (
            "id",
            "title",
            "content",
            "author",
            "author_name",
            "team_name",
            "types",
            "files",
            "links",
            "created_at",
            "updated_at",
        )
        read_only_fields = ("author", "team_name", "author_name")


class NoticeCreateUpdateSerializer(serializers.ModelSerializer):
    """생성/수정용: author, team_name 제외(뷰에서 주입), files/links 중첩."""
    files = NoticeFileSerializer(many=True, required=False)
    links = NoticeLinkSerializer(many=True, required=False)

    class Meta:
        model = Notice
        fields = ("title", "content", "types", "files", "links")

    def _validate_file(self, f):
        if f.size > MAX_FILE_SIZE_BYTES:
            raise serializers.ValidationError(
                {"files": f"파일 크기는 {MAX_FILE_SIZE_BYTES // (1024**3)}GB 이하여야 합니다."}
            )
        ext = (f.name.split(".")[-1] or "").lower()
        if ext not in ALLOWED_EXTENSIONS:
            raise serializers.ValidationError(
                {"files": f"허용 확장자: {', '.join(sorted(ALLOWED_EXTENSIONS))}"}
            )

    def validate(self, attrs):
        files_data = attrs.get("files") or []
        links_data = attrs.get("links") or []
        if len(files_data) > MAX_FILES_PER_NOTICE:
            raise serializers.ValidationError(
                {"files": f"공지당 첨부파일은 최대 {MAX_FILES_PER_NOTICE}개입니다."}
            )
        if len(links_data) > 10:
            raise serializers.ValidationError({"links": "공지당 링크는 최대 10개입니다."})
        for f in files_data:
            if isinstance(f, dict) and "file" in f and f["file"]:
                self._validate_file(f["file"])
        return attrs

    def create(self, validated_data):
        request = self.context.get("request")
        user = request.user if request else None
        if not user:
            raise serializers.ValidationError("작성자 정보가 없습니다.")
        files_data = validated_data.pop("files", [])
        links_data = validated_data.pop("links", [])
        notice = Notice.objects.create(
            author=user,
            team_name=user.team_name or "",
            **validated_data,
        )
        for f in files_data:
            up = f.get("file")
            if not up:
                continue
            fn = f.get("file_name") or getattr(up, "name", "") or ""
            ext = (fn.split(".")[-1] or "").lower()
            NoticeFile.objects.create(
                notice=notice,
                file=up,
                file_name=fn,
                ext=ext,
            )
        for link in links_data:
            NoticeLink.objects.create(notice=notice, **link)
        return notice

    def update(self, instance, validated_data):
        files_data = validated_data.pop("files", None)
        links_data = validated_data.pop("links", None)
        for key, value in validated_data.items():
            setattr(instance, key, value)
        instance.save()
        if files_data is not None:
            instance.files.all().delete()
            for f in files_data:
                up = f.get("file")
                if not up:
                    continue
                fn = f.get("file_name") or getattr(up, "name", "") or ""
                ext = (fn.split(".")[-1] or "").lower()
                NoticeFile.objects.create(
                    notice=instance,
                    file=up,
                    file_name=fn,
                    ext=ext,
                )
        if links_data is not None:
            instance.links.all().delete()
            for link in links_data:
                NoticeLink.objects.create(notice=instance, **link)
        return instance
