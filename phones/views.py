from django.shortcuts import render
from rest_framework.viewsets import ModelViewSet
from .models import Phone, Brend
from .serializers import PhoneSerializer, BrendSerializer

class PhoneViewSet(ModelViewSet):
    queryset = Phone.objects.all()
    serializer_class = PhoneSerializer


class BrendViewSet(ModelViewSet):
    queryset = Brend.objects.all()
    serializer_class = BrendSerializer