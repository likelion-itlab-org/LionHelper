"""
공지사항 생성 시 Slack 메시지 전송.
SLACK_WEBHOOK_URL이 설정된 경우에만 전송합니다.
"""

import logging

import httpx
from django.conf import settings
from django.db.models.signals import post_save
from django.dispatch import receiver

from .models import Notice

logger = logging.getLogger(__name__)


@receiver(post_save, sender=Notice)
def send_notice_to_slack(sender, instance, created, **kwargs):
    """공지사항 생성 시 Slack 웹훅으로 알림 전송."""
    if not created:
        return
    webhook_url = getattr(settings, "SLACK_WEBHOOK_URL", None) or ""
    if not webhook_url.strip():
        logger.debug("SLACK_WEBHOOK_URL 미설정, Slack 전송 생략")
        return
    payload = {
        "text": f"[공지] {instance.title}",
        "blocks": [
            {
                "type": "section",
                "text": {
                    "type": "mrkdwn",
                    "text": f"*{instance.title}*\n작성: {instance.team_name} | {instance.author.username}",
                },
            },
            {
                "type": "section",
                "text": {
                    "type": "mrkdwn",
                    "text": (instance.content[:200] + "…") if len(instance.content) > 200 else instance.content,
                },
            },
        ],
    }
    try:
        with httpx.Client() as client:
            resp = client.post(webhook_url, json=payload, timeout=10.0)
            resp.raise_for_status()
    except Exception as e:
        logger.warning("Slack 공지 전송 실패: %s", e)
