from django.contrib import admin
from .models import Property


@admin.register(Property)
class PropertyAdmin(admin.ModelAdmin):

    list_display = (
        'title',
        'locality',
        'property_type',
        'listing_type',
        'price',
        'bhk',
        'is_active'
    )

    list_filter = (
        'locality',
        'property_type',
        'listing_type',
        'availability'
    )

    search_fields = (
        'title',
        'locality'
    )