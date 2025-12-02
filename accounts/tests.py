from django.test import TestCase, Client
from django.urls import reverse
from django.contrib.auth import get_user_model
import json


class RegistrationTest(TestCase):
	def setUp(self):
		self.client = Client()
		self.url = '/api/register/'

	def test_register_creates_user(self):
		data = {
			'username': 'unittest_user',
			'email': 'unit@example.com',
			'password': 'Aa123456',
			'password_confirm': 'Aa123456'
		}
		resp = self.client.post(self.url, json.dumps(data), content_type='application/json')
		self.assertEqual(resp.status_code, 201)
		User = get_user_model()
		self.assertTrue(User.objects.filter(email='unit@example.com').exists())
