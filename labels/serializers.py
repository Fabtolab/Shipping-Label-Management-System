from rest_framework import serializers
from .models import ShippingLabel


class ShippingLabelSerializer(serializers.ModelSerializer):
    class Meta:
        model = ShippingLabel
        fields = '__all__'