from django.urls import path
from .views import WebhookListView, WebhookDetailView

urlpatterns = [
    path('', WebhookListView.as_view(), name='webhook-list'),
    path('<int:pk>/', WebhookDetailView.as_view(), name='webhook-detail'),
]