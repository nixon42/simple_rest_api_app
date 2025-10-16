from django.db import models

class IrisPredictionLog(models.Model):
    # Fitur Input (diterima dari POST request)
    sepal_length = models.FloatField()
    sepal_width = models.FloatField()
    petal_length = models.FloatField()
    petal_width = models.FloatField()
    
    # Hasil Prediksi (diberikan oleh model ML)
    predicted_species = models.CharField(max_length=50) 
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Prediksi: {self.predicted_species}"