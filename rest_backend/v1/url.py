from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import  IrisLogViewSet

router = DefaultRouter()
router.register(r'logs', IrisLogViewSet, basename='irislog')

urlpatterns = [
    path('', include(router.urls)),
]