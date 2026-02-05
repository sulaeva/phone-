from django.urls import path, include
from .views import PhoneViewSet, BrendViewSet
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register(r'phones', PhoneViewSet)
router.register(r'brends', BrendViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
