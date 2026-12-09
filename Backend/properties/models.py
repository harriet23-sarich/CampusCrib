from accounts.models import User
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models


class Property(models.Model):

    class HouseType(models.TextChoices):
        SINGLE_ROOM = 'SINGLE_ROOM', 'Single Room'
        BEDSITTER = 'BEDSITTER', 'Bedsitter'
        HOSTEL_ROOM = 'HOSTEL_ROOM', 'Hostel Room'
        ONE_BEDROOM = 'ONE_BEDROOM', 'One Bedroom'
        TWO_BEDROOM = 'TWO_BEDROOM', 'Two Bedroom'

    landlord = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='properties'
    )

    title = models.CharField(max_length=200)

    description = models.TextField()

    location = models.CharField(max_length=200)

    rent = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    house_type = models.CharField(
        max_length=20,
        choices=HouseType.choices
    )

    bedrooms = models.PositiveIntegerField(default=0)

    number_of_beds = models.PositiveIntegerField(default=0)

    amenities = models.TextField(blank=True)

    is_available = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title

class PropertyImage(models.Model):

    property = models.ForeignKey(
        Property,
        on_delete=models.CASCADE,
        related_name='images'
    )

    image = models.ImageField(upload_to='property_images/')

    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Image for {self.property.title}"


class PropertyVideo(models.Model):

    property = models.ForeignKey(
        Property,
        on_delete=models.CASCADE,
        related_name='videos'
    )

    video = models.FileField(
        upload_to='property_videos/'
    )

    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Video for {self.property.title}"


class PropertyRating(models.Model):

    student = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='property_ratings'
    )

    property = models.ForeignKey(
        Property,
        on_delete=models.CASCADE,
        related_name='ratings'
    )

    rating = models.PositiveIntegerField(
        validators=[
            MinValueValidator(1),
            MaxValueValidator(5),
        ]
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:
        constraints = [  # noqa: RUF012
            models.UniqueConstraint(
                fields=['student', 'property'],
                name='unique_student_property_rating'
            )
        ]

    def __str__(self):
        return (
            f'{self.student.username} - '
            f'{self.property.title} - '
            f'{self.rating}/5'
        )


