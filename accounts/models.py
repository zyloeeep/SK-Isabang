from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    class Role(models.TextChoices):
        SUPER_ADMIN = 'super_admin', 'Super Admin'
        CHAIRPERSON = 'chairperson', 'SK Chairperson'
        SECRETARY = 'secretary', 'SK Secretary'
        TREASURER = 'treasurer', 'SK Treasurer'
        STAFF = 'staff', 'SK Staff'
        YOUTH = 'youth', 'Youth (public user)'

    role = models.CharField(
        max_length=20,
        choices=Role.choices,
        default=Role.YOUTH,
    )

    def __str__(self):
        return self.username