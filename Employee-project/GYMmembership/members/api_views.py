from rest_framework import viewsets
from .models import Member, Membership
from .serializer import MemberSerializer, MembershipSerializer


class MembershipViewSet(viewsets.ModelViewSet):
    """CRUD API viewset for gym memberships."""

    queryset = Membership.objects.all()
    serializer_class = MembershipSerializer


class MemberViewSet(viewsets.ModelViewSet):
    """CRUD API viewset for gym members."""

    queryset = Member.objects.select_related('membership').all()
    serializer_class = MemberSerializer
