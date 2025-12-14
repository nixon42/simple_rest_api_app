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


class ChurnPredictionLog(models.Model):
    class TVSubscriber(models.IntegerChoices):
        NO = 0, "No"
        YES = 1, "Yes"

    class MoviePackageSubscriber(models.IntegerChoices):
        NO = 0, "No"
        YES = 1, "Yes"

    # Fitur Input (diterima dari POST request)
    is_tv_subcriber = models.IntegerField(
        choices=TVSubscriber.choices, default=TVSubscriber.NO)
    is_movie_package_subcriber = models.IntegerField(
        choices=MoviePackageSubscriber.choices, default=MoviePackageSubscriber.NO)
    subscription_age = models.FloatField()
    bill_avg = models.FloatField()
    reamining_contract = models.FloatField()
    service_failure_count = models.IntegerField()
    download_avg = models.FloatField()
    upload_avg = models.FloatField()
    download_over_limit = models.IntegerField()

    # Hasil Prediksi (diberikan oleh model ML)
    predicted_churn = models.BooleanField()
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Prediksi Churn: {self.predicted_churn}"
