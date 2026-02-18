from django.urls import path
from .views import ResumeUploadAPIView,JobDescriptionCreateAPIView,JDMatchResultsAPIView,JobDescriptionListAPIView

urlpatterns = [
    path("upload/", ResumeUploadAPIView.as_view()),
    path("jd/create/", JobDescriptionCreateAPIView.as_view()),
    path("jd/<int:jd_id>/matches/", JDMatchResultsAPIView.as_view()),
    path("jd/", JobDescriptionListAPIView.as_view()),
]
