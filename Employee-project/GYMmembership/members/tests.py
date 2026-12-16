from django.test import TestCase
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from .models import Member, Membership


class MemberViewTests(TestCase):
    """Tests for Gym Member CRUD web views and membership dropdown."""

    def setUp(self):
        self.gold = Membership.objects.create(title='Gold')
        self.silver = Membership.objects.create(title='Silver')
        self.member = Member.objects.create(
            name='Rohan Patel',
            age=26,
            city='Mumbai',
            membership=self.gold,
        )

    def test_root_redirects_to_member_list(self):
        response = self.client.get('/')
        self.assertRedirects(response, reverse('member_list'))

    def test_member_list_view(self):
        response = self.client.get(reverse('member_list'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'members/member_list.html')
        self.assertContains(response, 'Rohan Patel')
        self.assertContains(response, 'Gold')

    def test_member_create_form_renders_membership_dropdown(self):
        response = self.client.get(reverse('member_add'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, '<select name="membership"', html=False)
        self.assertContains(response, f'<option value="{self.gold.pk}">Gold</option>', html=False)
        self.assertContains(response, f'<option value="{self.silver.pk}">Silver</option>', html=False)

    def test_member_create_view(self):
        response = self.client.post(
            reverse('member_add'),
            {
                'name': 'Priya Sharma',
                'age': 24,
                'city': 'Pune',
                'membership': self.silver.pk,
            },
        )
        self.assertRedirects(response, reverse('member_list'))
        created = Member.objects.get(name='Priya Sharma')
        self.assertEqual(created.membership, self.silver)

    def test_member_update_view(self):
        response = self.client.post(
            reverse('member_edit', args=[self.member.pk]),
            {
                'name': 'Rohan Patel',
                'age': 27,
                'city': 'Delhi',
                'membership': self.silver.pk,
            },
        )
        self.assertRedirects(response, reverse('member_list'))
        self.member.refresh_from_db()
        self.assertEqual(self.member.age, 27)
        self.assertEqual(self.member.city, 'Delhi')
        self.assertEqual(self.member.membership, self.silver)

    def test_member_delete_view_get_and_post(self):
        get_response = self.client.get(reverse('member_delete', args=[self.member.pk]))
        self.assertEqual(get_response.status_code, 200)
        self.assertTemplateUsed(get_response, 'members/member_delete.html')

        post_response = self.client.post(reverse('member_delete', args=[self.member.pk]))
        self.assertRedirects(post_response, reverse('member_list'))
        self.assertFalse(Member.objects.filter(pk=self.member.pk).exists())


class MemberAPITests(APITestCase):
    """Tests for Member and Membership REST API endpoints."""

    def setUp(self):
        self.platinum = Membership.objects.create(title='Platinum')
        self.member = Member.objects.create(
            name='Ananya Verma',
            age=29,
            city='Bengaluru',
            membership=self.platinum,
        )

    def test_list_memberships(self):
        response = self.client.get('/api/memberships/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data[0]['title'], 'Platinum')

    def test_list_members(self):
        response = self.client.get('/api/members/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data[0]['name'], 'Ananya Verma')
        self.assertEqual(response.data[0]['membership_title'], 'Platinum')

    def test_create_member_api(self):
        response = self.client.post(
            '/api/members/',
            {
                'name': 'Vikram Rao',
                'age': 31,
                'city': 'Hyderabad',
                'membership': self.platinum.pk,
            },
            format='json',
        )
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Member.objects.count(), 2)
