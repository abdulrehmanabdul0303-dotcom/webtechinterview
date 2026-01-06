from rest_framework import serializers
from .models import Task

class TaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = ["id", "title", "description", "status", "created_at"]
        read_only_fields = ["id", "created_at"]


class TaskStatusUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = ["status"]

    def validate_status(self, value):
        allowed = {Task.Status.PENDING, Task.Status.IN_PROGRESS, Task.Status.COMPLETED}
        if value not in allowed:
            raise serializers.ValidationError(
                "Invalid status. Allowed: pending, in_progress, completed."
            )
        return value
