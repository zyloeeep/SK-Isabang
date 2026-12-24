from django.conf import settings
from django.db import models


class Program(models.Model):
    class Category(models.TextChoices):
        EDUCATIONAL = 'educational', 'Educational'
        SPORTS = 'sports', 'Sports'
        LEADERSHIP = 'leadership', 'Leadership'
        LIVELIHOOD = 'livelihood', 'Livelihood'
        COMMUNITY = 'community', 'Community Development'
        OTHER = 'other', 'Other'

    class Status(models.TextChoices):
        DRAFT = 'draft', 'Draft'
        PUBLISHED = 'published', 'Published'

    title = models.CharField(max_length=200)
    category = models.CharField(
        max_length=20,
        choices=Category.choices,
        default=Category.OTHER,
    )
    summary = models.CharField(max_length=300)
    description = models.TextField()
    status = models.CharField(
        max_length=10,
        choices=Status.choices,
        default=Status.DRAFT,
    )
    is_featured = models.BooleanField(default=False)
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='programs',
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.title