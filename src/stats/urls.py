from django.urls import path
from . import views

urlpatterns = [
    path('exam/<int:exam_id>/stats/', views.exam_stats, name='exam_stats'),
]
