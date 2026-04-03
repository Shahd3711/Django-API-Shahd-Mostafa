from django.urls import path
from .views import GradeListCreateAPIView, GradeDetailAPIView
urlpatterns = [
    path('', GradeListCreateAPIView.as_view()),
    path('<int:id>/', GradeDetailAPIView.as_view()),
]