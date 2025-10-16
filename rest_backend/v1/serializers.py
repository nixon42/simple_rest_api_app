from rest_framework import serializers
from .models import IrisPredictionLog

class IrisLogSerializer(serializers.ModelSerializer):
    class Meta:
        model = IrisPredictionLog
        fields = ('id', 'sepal_length', 'sepal_width', 'petal_length', 'petal_width', 'predicted_species', 'timestamp')
        read_only_fields = ('id', 'predicted_species', 'timestamp')