from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import IrisLogViewSet, ChunLogViewSet

router = DefaultRouter()
router.register(r'logs', ChunLogViewSet, basename='chrunlog')

urlpatterns = [
    path('', include(router.urls)),
]