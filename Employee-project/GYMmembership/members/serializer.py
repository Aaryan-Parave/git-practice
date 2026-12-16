from rest_framework import serializers
from .models import Member, Membership


class MembershipSerializer(serializers.ModelSerializer):
    """Serializer for Membership plans."""

    class Meta:
        model = Membership
        fields = '__all__'


class MemberSerializer(serializers.ModelSerializer):
    """Serializer for Member records including the membership title."""

    membership_title = serializers.CharField(source='membership.title', read_only=True)

    class Meta:
        model = Member
        fields = '__all__'
