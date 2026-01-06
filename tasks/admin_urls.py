from django.urls import path
from .views import AdminTaskSummaryView

urlpatterns = [
    path("task-summary/", AdminTaskSummaryView.as_view(), name="admin-task-summary"),
]
