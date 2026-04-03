from django.urls import path
from .views import SubjectListCreateAPIView, SubjectDetailAPIView
urlpatterns = [
    path('', SubjectListCreateAPIView.as_view()),
    path('<int:id>/', SubjectDetailAPIView.as_view()),
]