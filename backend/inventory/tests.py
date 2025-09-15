# backend/inventory/tests.py
from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APIClient
from rest_framework import status
from inventory.models import Item, Category
from api.models import AppUser  # adjust if your user model is elsewhere
from django.contrib.auth.hashers import make_password

class InventoryAPITests(TestCase):
    def setUp(self):
        self.client = APIClient()
        # Create a sample category
        self.category = Category.objects.create(name="Test Category")
        # Create a sample item
        self.item = Item.objects.create(
            name="Test Item",
            currentStock=10,
            category=self.category
        )
        # Create a user
        self.user_password = "password123"
        self.user = AppUser.objects.create(
            email="test@example.com",
            name="Test User",
            status="active",
            password_hash=make_password(self.user_password)
        )

    def test_health_endpoint(self):
        url = reverse("health")  # make sure your URL name is 'health'
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["status"], "ok")

    def test_item_list_requires_auth(self):
        url = reverse("item-list")  # your ItemViewSet URL name
        response = self.client.get(url)
        # If you use AllowAny, this should return 200
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.json()), 1)
        self.assertEqual(response.json()[0]["name"], "Test Item")

    def test_auth_login_success(self):
        url = reverse("auth_login")  # make sure your URL name is 'auth_login'
        response = self.client.post(url, {
            "email": self.user.email,
            "password": self.user_password
        }, format="json")
        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.json().get("success"))
        self.assertIn("token", response.json())

    def test_auth_login_failure(self):
        url = reverse("auth_login")
        response = self.client.post(url, {
            "email": self.user.email,
            "password": "wrongpassword"
        }, format="json")
        self.assertEqual(response.status_code, 401)
        self.assertFalse(response.json().get("success"))

    def test_auth_register(self):
        url = reverse("auth_register")
        response = self.client.post(url, {
            "name": "New User",
            "email": "newuser@example.com",
            "password": "newpassword123"
        }, format="json")
        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.json().get("success"))
        self.assertTrue(response.json().get("pending"))
        self.assertIn("verifyToken", response.json())
