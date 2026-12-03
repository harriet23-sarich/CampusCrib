from django.db import models
from accounts.models import User
from properties.models import Property


class PropertyRequest(models.Model):

    class RequestType(models.TextChoices):
        VIEWING = 'VIEWING', 'Viewing'
        RENTAL = 'RENTAL', 'Rental'

    class Status(models.TextChoices):
        PENDING = 'PENDING', 'Pending'
        ACCEPTED = 'ACCEPTED', 'Accepted'
        REJECTED = 'REJECTED', 'Rejected'
        CANCELLED = 'CANCELLED', 'Cancelled'

    student = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='property_requests'
    )

    property = models.ForeignKey(
        Property,
        on_delete=models.CASCADE,
        related_name='requests'
    )

    request_type = models.CharField(
        max_length=20,
        choices=RequestType.choices
    )

    message = models.TextField(blank=True)

    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.PENDING
    )

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f'{self.student.username} - {self.property.title}'
