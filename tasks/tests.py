from django.contrib.auth.models import User
from django.urls import reverse
from rest_framework.test import APITestCase
from rest_framework import status
from .models import Task

class TaskTests(APITestCase):
    def setUp(self):
        # Create users
        self.user = User.objects.create_user(username='user@test.com', email='user@test.com', password='password123')
        self.other_user = User.objects.create_user(username='other@test.com', email='other@test.com', password='password123')

        # URLs
        self.tasks_url = reverse('task-list-create')

        # Authenticate
        self.client.force_authenticate(user=self.user)

    def test_create_task(self):
        data = {"title": "My Task", "description": "Do work"}
        response = self.client.post(self.tasks_url, data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Task.objects.count(), 1)
        self.assertEqual(Task.objects.get().user, self.user)

    def test_list_tasks(self):
        # Create tasks for both users
        Task.objects.create(user=self.user, title="My Task")
        Task.objects.create(user=self.other_user, title="Other Task")

        response = self.client.get(self.tasks_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]['title'], "My Task")

    def test_update_status(self):
        task = Task.objects.create(user=self.user, title="Status Task")
        url = reverse('task-status-update', args=[task.id])
        data = {"status": "in_progress"}
        
        response = self.client.patch(url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        task.refresh_from_db()
        self.assertEqual(task.status, "in_progress")

    def test_update_other_user_task(self):
        task = Task.objects.create(user=self.other_user, title="Other Task")
        url = reverse('task-status-update', args=[task.id])
        data = {"status": "completed"}
        
        response = self.client.patch(url, data)
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
