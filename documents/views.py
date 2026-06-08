from rest_framework import permissions, generics
from rest_framework.parsers import MultiPartParser, FormParser
from .models import Document
from .serializers import DocumentSerializer


class IsOwnerOrReadOnly(permissions.BasePermission):
    """Object-level permission to only allow owners of a document to edit it."""

    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return True
        return obj.owner == request.user


class DocumentListView(generics.ListCreateAPIView):
    """List documents (owned by user) or create a new document."""

    serializer_class = DocumentSerializer
    permission_classes = [permissions.IsAuthenticated]
    parser_classes = [MultiPartParser, FormParser]

    def get_queryset(self):
        return Document.objects.filter(owner=self.request.user)

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)


class DocumentDetailView(generics.RetrieveUpdateDestroyAPIView):
    """Retrieve, update or delete a document."""

    serializer_class = DocumentSerializer
    permission_classes = [IsOwnerOrReadOnly]

    def get_queryset(self):
        return Document.objects.filter(owner=self.request.user)