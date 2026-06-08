from django.urls import path
from .views import AnalysisResultDetailView

urlpatterns = [
    path('<int:pk>/', AnalysisResultDetailView.as_view(),
         name='analysis-detail'),
]