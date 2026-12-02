from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .models import Expense


class ExpenseTests(TestCase):
    def setUp(self):
        self.a = User.objects.create_user("a", password="pass12345")
        self.b = User.objects.create_user("b", password="pass12345")
        self.exp = Expense.objects.create(user=self.a, title="Tea", amount=20)

    def test_login_required(self):
        r = self.client.get(reverse("expense_list"))
        self.assertEqual(r.status_code, 302)

    def test_user_cannot_edit_other_users_expense(self):
        self.client.login(username="b", password="pass12345")
        r = self.client.get(reverse("expense_edit", args=[self.exp.pk]))
        self.assertEqual(r.status_code, 404)

    def test_create_expense(self):
        self.client.login(username="a", password="pass12345")
        self.client.post(reverse("expense_add"), {
            "title": "Bus", "amount": "35.50", "category": "travel", "date": "2026-12-01",
        })
        self.assertEqual(Expense.objects.filter(user=self.a).count(), 2)
