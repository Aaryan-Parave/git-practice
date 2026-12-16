from django.db import models


class Membership(models.Model):
    """Represents a gym membership plan/title selectable by members."""

    title = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.title


class Member(models.Model):
    """Represents a gym member linked to a membership plan."""

    name = models.CharField(max_length=100)
    age = models.PositiveIntegerField()
    city = models.CharField(max_length=100)
    membership = models.ForeignKey(
        Membership,
        on_delete=models.CASCADE,
        related_name='members',
    )

    def __str__(self):
        return self.name
