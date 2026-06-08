from rest_framework import serializers
from .models import AnalysisResult


class AnalysisResultSerializer(serializers.ModelSerializer):
    document_title = serializers.CharField(
        source='document.title', read_only=True
    )

    class Meta:
        model = AnalysisResult
        fields = ('id', 'document', 'document_title', 'sentiment',
                  'keywords', 'entities', 'created_at')
        read_only_fields = ('id', 'created_at')