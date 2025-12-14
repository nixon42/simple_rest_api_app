from rest_framework import serializers
from .models import IrisPredictionLog, ChurnPredictionLog

class IrisLogSerializer(serializers.ModelSerializer):
    class Meta:
        model = IrisPredictionLog
        fields = ('id', 'sepal_length', 'sepal_width', 'petal_length', 'petal_width', 'predicted_species', 'timestamp')
        read_only_fields = ('id', 'predicted_species', 'timestamp')


class ChurnLogSerializer(serializers.ModelSerializer):
    class Meta:
        model = ChurnPredictionLog
        fields = ('id', 'is_tv_subcriber', 'is_movie_package_subcriber', 'subscription_age', 'bill_avg', 'reamining_contract',
                  'service_failure_count', 'download_avg', 'upload_avg', 'download_over_limit', 'predicted_churn', 'timestamp')
        read_only_fields = ('id', 'predicted_churn', 'timestamp')
