from django.db import models
from documents.models import Document


class AnalysisResult(models.Model):
    """Analysis result for a document."""

    document = models.OneToOneField(
        Document,
        on_delete=models.CASCADE,
        related_name='analysis',
    )
    sentiment = models.CharField(max_length=10, choices=[
        ('positive', 'Positive'),
        ('negative', 'Negative'),
        ('neutral', 'Neutral'),
    ])
    keywords = models.JSONField(default=list)
    entities = models.JSONField(default=list)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Analysis for {self.document.title}"