from django.test import TestCase, Client
from django.urls import reverse
from django.contrib.auth.models import User


class AccountsTestCase(TestCase):
    def setUp(self):
        self.client = Client()

    def test_registration(self):
        register_data = {
            'username': 'newuser',
            'email': 'newuser@example.com',
            'first_name': 'New',
            'last_name': 'User',
            'phone': '9123456789',
            'city': 'New Delhi',
            'address': 'Street 5, Patel Nagar',
            'password': 'secretpassword123',
            'confirm_password': 'secretpassword123',
        }
        response = self.client.post(reverse('accounts:register'), register_data, follow=True)
        self.assertEqual(response.status_code, 200)
        self.assertTrue(User.objects.filter(username='newuser').exists())

    def test_login_and_logout(self):
        User.objects.create_user(username='loginuser', password='password123')
        login_data = {
            'username': 'loginuser',
            'password': 'password123',
        }
        response = self.client.post(reverse('accounts:login'), login_data, follow=True)
        self.assertEqual(response.status_code, 200)

        # Logout
        logout_response = self.client.get(reverse('accounts:logout'), follow=True)
        self.assertEqual(logout_response.status_code, 200)
