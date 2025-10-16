import joblib
import os
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.conf import settings 
from .models import IrisPredictionLog
from rest_framework import viewsets
from rest_framework import filters
from .serializers import IrisLogSerializer

# --- Memuat Model ML (dilakukan hanya sekali saat server dimulai) ---
# Pastikan file model berada di direktori yang benar (misalnya, di root app Anda)
MODEL_PATH = os.path.join(settings.BASE_DIR, "..", 'train_model', 'iris_model_knn.pkl')
SPECIES_PATH = os.path.join(settings.BASE_DIR, "..", 'train_model', 'iris_species_names.pkl')

try:
    iris_model = joblib.load(MODEL_PATH)
    iris_species_names = joblib.load(SPECIES_PATH)
    print("Model Iris berhasil dimuat!")
except Exception as e:
    print(f"Gagal memuat model: {e}")
    iris_model = None
    iris_species_names = None

class IrisLogViewSet(viewsets.ModelViewSet):
    """CRUD endpoint for IrisPredictionLog"""
    queryset = IrisPredictionLog.objects.all().order_by('-timestamp')
    serializer_class = IrisLogSerializer
    filter_backends = [filters.OrderingFilter, filters.SearchFilter]
    ordering_fields = ['timestamp', 'sepal_length', 'sepal_width', 'petal_length', 'petal_width']
    search_fields = ['predicted_species']

    def perform_create(self, serializer):
        # If predicted_species not provided (read-only), compute using loaded model
        if iris_model:
            data = serializer.validated_data
            features = [
                data['sepal_length'],
                data['sepal_width'],
                data['petal_length'],
                data['petal_width']
            ]
            prediction_index = iris_model.predict([features])[0]
            predicted_species = iris_species_names[prediction_index]
            serializer.save(predicted_species=predicted_species)
        else:
            # save without prediction if model isn't available
            serializer.save()