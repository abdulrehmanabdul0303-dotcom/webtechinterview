from rest_framework import generics, permissions, status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAdminUser, IsAuthenticated
from django.db.models import Count, Q
from django.contrib.auth.models import User

from .models import Task
from .serializers import TaskSerializer, TaskStatusUpdateSerializer
from .permissions import IsOwner


class TaskListCreateView(generics.ListCreateAPIView):
    serializer_class = TaskSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Task.objects.filter(user=self.request.user).order_by("-created_at")

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class TaskStatusUpdateView(generics.UpdateAPIView):
    permission_classes = [permissions.IsAuthenticated, IsOwner]
    serializer_class = TaskStatusUpdateSerializer
    queryset = Task.objects.all()
    http_method_names = ["patch", "put"]

    def update(self, request, *args, **kwargs):
        super().update(request, *args, **kwargs)
        # Return the full updated task representation
        task = self.get_object()
        return Response(TaskSerializer(task).data, status=status.HTTP_200_OK)


class TaskDetailView(generics.RetrieveUpdateDestroyAPIView):
    """
    CRUD for single task. Restricted to owner.
    """
    serializer_class = TaskSerializer
    permission_classes = [permissions.IsAuthenticated, IsOwner]
    queryset = Task.objects.all()


class AdminTaskSummaryView(APIView):
    permission_classes = [IsAdminUser]

    def get(self, request):
        # Aggregate tasks per user in ONE query (fast + ORM-based)
        rows = (
            User.objects
            .annotate(
                total_tasks=Count("tasks", distinct=True),
                completed_tasks=Count("tasks", filter=Q(tasks__status="completed"), distinct=True),
                pending_tasks=Count("tasks", filter=Q(tasks__status="pending"), distinct=True),
                in_progress_tasks=Count("tasks", filter=Q(tasks__status="in_progress"), distinct=True),
            )
            .values(
                "id",
                "email",
                "total_tasks",
                "completed_tasks",
                "pending_tasks",
                "in_progress_tasks",
            )
            .order_by("id")
        )

        return Response({
            "count": len(rows),
            "results": list(rows),
        })

class TaskSummaryView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        user = request.user

        total_tasks = Task.objects.filter(user=user).count()

        # Count by status (single DB query)
        rows = (
            Task.objects.filter(user=user)
            .values("status")
            .annotate(c=Count("id"))
        )

        counts = {r["status"]: r["c"] for r in rows}

        completed = counts.get(Task.Status.COMPLETED, 0)
        pending = counts.get(Task.Status.PENDING, 0)
        in_progress = counts.get(Task.Status.IN_PROGRESS, 0)

        return Response({
            "total_tasks": total_tasks,
            "completed_tasks": completed,
            "pending_tasks": pending,
            "in_progress_tasks": in_progress,
        })
