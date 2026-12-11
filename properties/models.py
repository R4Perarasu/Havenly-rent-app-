from django.db import models

class Property(models.Model):

    PROPERTY_TYPES = [
        ('Apartment', 'Apartment'),
        ('Independent House', 'Independent House'),
        ('PG', 'PG'),
    ]

    LISTING_TYPES = [
        ('Rent', 'Rent'),
        ('Lease', 'Lease'),
    ]

    FURNISHING_TYPES = [
        ('Fully furnished', 'Fully furnished'),
        ('Semi-furnished', 'Semi-furnished'),
        ('Unfurnished', 'Unfurnished'),
    ]

    AVAILABILITY_CHOICES = [
        ('Ready to move', 'Ready to move'),
        ('Within 30 days', 'Within 30 days'),
    ]

    title = models.CharField(max_length=200)

    locality = models.CharField(max_length=100)

    property_type = models.CharField(
        max_length=50,
        choices=PROPERTY_TYPES
    )

    listing_type = models.CharField(
        max_length=20,
        choices=LISTING_TYPES
    )

    price = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    deposit = models.DecimalField(
        max_digits=12,
        decimal_places=2
    )

    bhk = models.PositiveIntegerField()

    area = models.PositiveIntegerField()

    furnishing = models.CharField(
        max_length=30,
        choices=FURNISHING_TYPES
    )

    availability = models.CharField(
        max_length=30,
        choices=AVAILABILITY_CHOICES
    )

    description = models.TextField()

    image_url = models.URLField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.title