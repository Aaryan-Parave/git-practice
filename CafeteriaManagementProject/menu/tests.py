from decimal import Decimal

from django.contrib import admin
from django.test import TestCase
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from CafeManagementSystem import wsgi
from .models import MenuItem


class MenuWebUITests(TestCase):
    def test_root_redirects_to_menu_list(self):
        response = self.client.get('/')
        self.assertRedirects(response, reverse('item_list'))

    def test_admin_registration_and_wsgi_app(self):
        self.assertIn(MenuItem, admin.site._registry)
        self.assertIs(wsgi.app, wsgi.application)

    def test_menu_crud_flow(self):
        # Empty list page
        list_url = reverse('item_list')
        response = self.client.get(list_url)
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Cafe Management System')
        self.assertContains(response, 'No menu items found.')

        # Create item
        add_url = reverse('item_add')
        add_page = self.client.get(add_url)
        self.assertEqual(add_page.status_code, 200)
        self.assertContains(add_page, 'form-control')
        self.assertContains(add_page, 'form-select')
        self.assertContains(add_page, '<select')
        self.assertContains(add_page, 'Beverages')
        self.assertContains(add_page, 'Snacks')

        response = self.client.post(
            add_url,
            {
                'item_name': 'Espresso',
                'type': 'Beverages',
                'price': '3.50',
            },
        )
        self.assertRedirects(response, list_url)
        item = MenuItem.objects.get(item_name='Espresso')
        self.assertEqual(item.price, Decimal('3.50'))

        # List displays created item
        response = self.client.get(list_url)
        self.assertContains(response, 'Espresso')
        self.assertContains(response, 'Beverages')
        self.assertContains(response, '3.50')

        # Update item
        edit_url = reverse('item_edit', args=[item.pk])
        response = self.client.post(
            edit_url,
            {
                'item_name': 'Double Espresso',
                'type': 'Beverages',
                'price': '4.25',
            },
        )
        self.assertRedirects(response, list_url)
        item.refresh_from_db()
        self.assertEqual(item.item_name, 'Double Espresso')
        self.assertEqual(item.price, Decimal('4.25'))

        # Invalid type is rejected by the form
        invalid_response = self.client.post(
            add_url,
            {
                'item_name': 'Mystery Item',
                'type': 'InvalidCategory',
                'price': '1.00',
            },
        )
        self.assertEqual(invalid_response.status_code, 200)
        self.assertFalse(MenuItem.objects.filter(item_name='Mystery Item').exists())

        # Delete item
        delete_url = reverse('item_delete', args=[item.pk])
        confirm_page = self.client.get(delete_url)
        self.assertEqual(confirm_page.status_code, 200)
        self.assertContains(confirm_page, 'Double Espresso')

        response = self.client.post(delete_url)
        self.assertRedirects(response, list_url)
        self.assertFalse(MenuItem.objects.filter(pk=item.pk).exists())


class MenuItemAPITests(APITestCase):
    def test_api_crud(self):
        list_url = '/api/items/'

        # Create
        response = self.client.post(
            list_url,
            {
                'item_name': 'Croissant',
                'type': 'Snacks',
                'price': '2.75',
            },
            format='json',
        )
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        item_id = response.data['id']

        # List
        response = self.client.get(list_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]['item_name'], 'Croissant')

        # Retrieve
        detail_url = f'/api/items/{item_id}/'
        response = self.client.get(detail_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['price'], '2.75')

        # Update
        response = self.client.patch(
            detail_url,
            {'price': '3.00'},
            format='json',
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['price'], '3.00')

        # Delete
        response = self.client.delete(detail_url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(MenuItem.objects.count(), 0)
