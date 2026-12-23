from django.contrib import admin

from .models import Announcement


@admin.register(Announcement)
class AnnouncementAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'status', 'published_at', 'author')
    list_filter = ('category', 'status')
    search_fields = ('title', 'summary')