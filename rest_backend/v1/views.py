import joblib
import os
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.conf import settings 
from .models import IrisPredictionLog, ChurnPredictionLog
from rest_framework import viewsets
from rest_framework import filters
from .serializers import IrisLogSerializer, ChurnLogSerializer

# --- Memuat Model ML (dilakukan hanya sekali saat server dimulai) ---
# Pastikan file model berada di direktori yang benar (misalnya, di root app Anda)
MODEL_PATH = os.path.join(settings.BASE_DIR, "..",
                          'train_model', 'model_knn.pkl')
LABEL_PATH = os.path.join(settings.BASE_DIR, "..",
                          'train_model', 'model_knn_label.pkl')

try:
    model = joblib.load(MODEL_PATH)
    model_label = joblib.load(LABEL_PATH)
    print("Model Iris berhasil dimuat!")
except Exception as e:
    print(f"Gagal memuat model: {e}")
    model = None
    model_label = None


class ChunLogViewSet(viewsets.ModelViewSet):
    """CRUD endpoint for ChurnPredictionLog"""
    queryset = ChurnPredictionLog.objects.all().order_by('-timestamp')
    serializer_class = ChurnLogSerializer
    filter_backends = [filters.OrderingFilter, filters.SearchFilter]
    ordering_fields = ['timestamp', 'subscription_age', 'bill_avg', 'reamining_contract',
                       'service_failure_count', 'download_avg', 'upload_avg', 'download_over_limit']
    search_fields = ['predicted_churn']

    def perform_create(self, serializer):
        # If predicted_churn not provided (read-only), compute using loaded model
        if model:
            data = serializer.validated_data
            features = [
                data['is_tv_subcriber'],
                data['is_movie_package_subcriber'],
                data['subscription_age'],
                data['bill_avg'],
                data['reamining_contract'],
                data['service_failure_count'],
                data['download_avg'],
                data['upload_avg'],
                data['download_over_limit']
            ]
            prediction_index = model.predict([features])[0]
            predicted_churn = model_label[prediction_index]
            serializer.save(predicted_churn=predicted_churn)
        else:
            # save without prediction if model isn't available
            serializer.save()

class IrisLogViewSet(viewsets.ModelViewSet):
    """CRUD endpoint for IrisPredictionLog"""
    queryset = IrisPredictionLog.objects.all().order_by('-timestamp')
    serializer_class = IrisLogSerializer
    filter_backends = [filters.OrderingFilter, filters.SearchFilter]
    ordering_fields = ['timestamp', 'sepal_length', 'sepal_width', 'petal_length', 'petal_width']
    search_fields = ['predicted_species']

    def perform_create(self, serializer):
        # If predicted_species not provided (read-only), compute using loaded model
        if model:
            data = serializer.validated_data
            features = [
                data['sepal_length'],
                data['sepal_width'],
                data['petal_length'],
                data['petal_width']
            ]
            prediction_index = model.predict([features])[0]
            predicted_species = model_label[prediction_index]
            serializer.save(predicted_species=predicted_species)
        else:
            # save without prediction if model isn't available
            serializer.save()