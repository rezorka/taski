from http import HTTPStatus

from rest_framework.test import APITestCase

from .models import Task


class TaskiAPITestCase(APITestCase):
    url = '/api/tasks/'

    def test_list_exists(self):
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, HTTPStatus.OK)
        self.assertEqual(response.data, [])

    def test_task_creation(self):
        data = {'title': 'Docker', 'description': 'Test the API'}
        response = self.client.post(self.url, data, format='json')
        self.assertEqual(response.status_code, HTTPStatus.CREATED)
        task = Task.objects.get(pk=response.data['id'])
        self.assertEqual(task.title, data['title'])
        self.assertEqual(task.description, data['description'])
        self.assertFalse(task.completed)

    def test_complete_and_delete(self):
        task = Task.objects.create(title='CI', description='Check tests')
        url = f'{self.url}{task.pk}/'
        response = self.client.patch(url, {'completed': True}, format='json')
        self.assertEqual(response.status_code, HTTPStatus.OK)
        task.refresh_from_db()
        self.assertTrue(task.completed)
        self.assertEqual(self.client.delete(url).status_code, HTTPStatus.OK)
        self.assertFalse(Task.objects.filter(pk=task.pk).exists())
