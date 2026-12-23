from django.conf import settings
from django.db import models


class Announcement(models.Model):
    class Category(models.TextChoices):
        ANNOUNCEMENT = 'announcement', 'Announcement'
        YOUTH_ADVISORY = 'youth_advisory', 'Youth Advisory'
        COMMUNITY_UPDATE = 'community_update', 'Community Update'
        IMPORTANT_NOTICE = 'important_notice', 'Important Notice'

    class Status(models.TextChoices):
        DRAFT = 'draft', 'Draft'
        PUBLISHED = 'published', 'Published'

    title = models.CharField(max_length=200)
    category = models.CharField(
        max_length=20,
        choices=Category.choices,
        default=Category.ANNOUNCEMENT,
    )
    summary = models.CharField(max_length=300)
    body = models.TextField()
    status = models.CharField(
        max_length=10,
        choices=Status.choices,
        default=Status.DRAFT,
    )
    published_at = models.DateTimeField(null=True, blank=True)
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='announcements',
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-published_at', '-created_at']

    def __str__(self):
        return self.title