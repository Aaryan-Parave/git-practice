from django.test import TestCase
from .models import Employee

class EmployeeModelTest(TestCase):
    def setUp(self):
        self.employee = Employee.objects.create(
            name="Sahil",
            email = "Sahil@gmail.com",
            department = "IT",
            salary = 50000
        )

    def test_employee_creation(self):
        self.assertEqual(self.employee.name,"Sahil")

    def test_employee_email(self):
        self.assertEqual(self.employee.email,"Sahil@gmail.com")

    def test_employee_department(self):
        self.assertEqual(self.employee.department,"IT")

    def test_employee_salary(self):
        self.assertEqual(float(self.employee.salary),50000)

    def test_string_representation(self):
        self.assertEqual(str(self.employee),"Sahil")








































# from decimal import Decimal

# from django.test import TestCase
# from django.urls import reverse
# from rest_framework import status
# from rest_framework.test import APITestCase

# from .models import Employee


# class EmployeeViewTests(TestCase):
#     """Tests for Employee CRUD web views and root redirect."""

#     def setUp(self):
#         self.employee = Employee.objects.create(
#             name='Alice Smith',
#             email='alice@example.com',
#             department='Engineering',
#             salary=Decimal('75000.00'),
#         )

#     def test_root_redirects_to_employee_list(self):
#         response = self.client.get('/')
#         self.assertRedirects(response, reverse('employee_list'))

#     def test_employee_list_view(self):
#         response = self.client.get(reverse('employee_list'))
#         self.assertEqual(response.status_code, 200)
#         self.assertContains(response, 'Alice Smith')

#     def test_employee_create_view(self):
#         response = self.client.post(
#             reverse('employee_add'),
#             {
#                 'name': 'Bob Jones',
#                 'email': 'bob@example.com',
#                 'department': 'HR',
#                 'salary': '60000.00',
#             },
#         )
#         self.assertRedirects(response, reverse('employee_list'))
#         self.assertTrue(Employee.objects.filter(email='bob@example.com').exists())

#     def test_employee_update_view(self):
#         response = self.client.post(
#             reverse('employee_edit', args=[self.employee.pk]),
#             {
#                 'name': 'Alice Updated',
#                 'email': 'alice@example.com',
#                 'department': 'Platform',
#                 'salary': '85000.00',
#             },
#         )
#         self.assertRedirects(response, reverse('employee_list'))
#         self.employee.refresh_from_db()
#         self.assertEqual(self.employee.name, 'Alice Updated')
#         self.assertEqual(self.employee.department, 'Platform')

#     def test_employee_delete_view_get_uses_delete_template(self):
#         response = self.client.get(reverse('employee_delete', args=[self.employee.pk]))
#         self.assertEqual(response.status_code, 200)
#         self.assertTemplateUsed(response, 'employees/employee_delete.html')
#         self.assertContains(response, 'Delete Employee?')

#     def test_employee_delete_view_post_deletes_and_redirects(self):
#         response = self.client.post(reverse('employee_delete', args=[self.employee.pk]))
#         self.assertRedirects(response, reverse('employee_list'))
#         self.assertFalse(Employee.objects.filter(pk=self.employee.pk).exists())


# class EmployeeAPITests(APITestCase):
#     """Tests for Employee REST API endpoints."""

#     def setUp(self):
#         self.employee = Employee.objects.create(
#             name='Carol Lee',
#             email='carol@example.com',
#             department='Finance',
#             salary=Decimal('70000.00'),
#         )

#     def test_list_employees(self):
#         response = self.client.get('/api/employees/')
#         self.assertEqual(response.status_code, status.HTTP_200_OK)
#         self.assertEqual(len(response.data), 1)
#         self.assertEqual(response.data[0]['email'], 'carol@example.com')

#     def test_create_employee(self):
#         response = self.client.post(
#             '/api/employees/',
#             {
#                 'name': 'Dan Kim',
#                 'email': 'dan@example.com',
#                 'department': 'Sales',
#                 'salary': '55000.00',
#             },
#             format='json',
#         )
#         self.assertEqual(response.status_code, status.HTTP_201_CREATED)
#         self.assertEqual(Employee.objects.count(), 2)

#     def test_update_employee(self):
#         response = self.client.patch(
#             f'/api/employees/{self.employee.pk}/',
#             {'department': 'Operations'},
#             format='json',
#         )
#         self.assertEqual(response.status_code, status.HTTP_200_OK)
#         self.employee.refresh_from_db()
#         self.assertEqual(self.employee.department, 'Operations')

#     def test_delete_employee(self):
#         response = self.client.delete(f'/api/employees/{self.employee.pk}/')
#         self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
#         self.assertFalse(Employee.objects.filter(pk=self.employee.pk).exists())
