from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .api_views import MemberViewSet, MembershipViewSet

router = DefaultRouter()
router.register('members', MemberViewSet)
router.register('memberships', MembershipViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
