from django.contrib import admin
from .models import Webhook


@admin.register(Webhook)
class WebhookAdmin(admin.ModelAdmin):
    list_display = ('user', 'url', 'active', 'created_at')
    list_filter = ('active', 'created_at')
    search_fields = ('user__username', 'url')