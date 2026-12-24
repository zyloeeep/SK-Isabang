from django.contrib import admin

from .models import Program


@admin.register(Program)
class ProgramAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'status', 'is_featured', 'author')
    list_filter = ('category', 'status', 'is_featured')
    search_fields = ('title', 'summary')