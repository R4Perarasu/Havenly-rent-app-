from rest_framework import viewsets
from .models import Property
from .serializers import PropertySerializer


class PropertyViewSet(viewsets.ModelViewSet):

    queryset = Property.objects.filter(is_active=True)

    serializer_class = PropertySerializer