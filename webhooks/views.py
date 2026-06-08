from rest_framework import permissions, generics
from .models import Webhook
from .serializers import WebhookSerializer


class WebhookListView(generics.ListCreateAPIView):
    """List webhooks (owned by user) or create a new webhook."""

    serializer_class = WebhookSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Webhook.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class WebhookDetailView(generics.RetrieveUpdateDestroyAPIView):
    """Retrieve, update or delete a webhook."""

    serializer_class = WebhookSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Webhook.objects.filter(user=self.request.user)