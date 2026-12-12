from django.test import TestCase
from django.urls import reverse

from .forms import StudentForm
from .models import Department, Student


class StudentViewsAndFormTests(TestCase):
    def setUp(self):
        self.department = Department.objects.create(name="Computer Science")
        self.student = Student.objects.create(
            name="Alice",
            email="alice@example.com",
            age=20,
            department=self.department,
        )

    def test_root_redirects_to_student_list(self):
        response = self.client.get("/")
        self.assertRedirects(response, reverse("student_list"))

    def test_student_list_view(self):
        response = self.client.get(reverse("student_list"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Alice")

    def test_student_detail_view(self):
        response = self.client.get(reverse("student_detail", args=[self.student.pk]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "alice@example.com")
        self.assertContains(response, "Computer Science")

    def test_student_create_get_and_post(self):
        get_response = self.client.get(reverse("student_add"))
        self.assertEqual(get_response.status_code, 200)
        self.assertContains(get_response, "csrfmiddlewaretoken")

        post_response = self.client.post(
            reverse("student_add"),
            {
                "name": "Bob",
                "email": "bob@example.com",
                "age": 21,
                "department": self.department.pk,
            },
        )
        self.assertRedirects(post_response, reverse("student_list"))
        self.assertTrue(Student.objects.filter(email="bob@example.com").exists())

    def test_student_form_rejects_underage(self):
        form = StudentForm(
            data={
                "name": "Young",
                "email": "young@example.com",
                "age": 17,
                "department": self.department.pk,
            }
        )
        self.assertFalse(form.is_valid())
        self.assertIn("age", form.errors)
