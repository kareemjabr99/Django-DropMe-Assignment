from rest_framework import serializers
from .models import RecyclingActivity


class DepositSerializer(serializers.ModelSerializer):
    def validate_weight_grams(self, value):
        if value <= 0:
            raise serializers.ValidationError("Weight must be greater than zero.")
        return value

    class Meta:
        model = RecyclingActivity
        fields = ['rvm', 'weight_grams', 'material_type']
