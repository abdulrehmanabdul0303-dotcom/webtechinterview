from django.urls import path
from .views import TaskListCreateView, TaskStatusUpdateView, TaskDetailView, TaskSummaryView

urlpatterns = [
    path("tasks/", TaskListCreateView.as_view(), name="task-list-create"),
    path("tasks/summary/", TaskSummaryView.as_view(), name="task-summary"),
    path("tasks/<int:pk>/", TaskDetailView.as_view(), name="task-detail"),
    path("tasks/<int:pk>/status/", TaskStatusUpdateView.as_view(), name="task-status-update"),
]
