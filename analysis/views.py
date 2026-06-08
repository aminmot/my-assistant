from rest_framework import permissions, generics, status
from rest_framework.response import Response
from documents.models import Document
from .models import AnalysisResult
from .serializers import AnalysisResultSerializer


class IsOwnerOrReadOnly(permissions.BasePermission):
    """Object-level permission to only allow owners to edit."""

    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return True
        return obj.document.owner == request.user


class AnalysisResultDetailView(generics.RetrieveAPIView):
    """Retrieve an analysis result."""

    serializer_class = AnalysisResultSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return AnalysisResult.objects.filter(
            document__owner=self.request.user
        )