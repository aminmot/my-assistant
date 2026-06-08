from django.contrib import admin
from .models import AnalysisResult


@admin.register(AnalysisResult)
class AnalysisResultAdmin(admin.ModelAdmin):
    list_display = ('document', 'sentiment', 'created_at')
    list_filter = ('sentiment', 'created_at')
    search_fields = ('document__title',)