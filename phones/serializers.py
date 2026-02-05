from rest_framework import serializers
from .models import Phone, Brend


class PhoneSerializer(serializers.ModelSerializer):
    class Meta:
        model = Phone
        fields = '__all__'


class BrendSerializer(serializers.ModelSerializer):
    class Meta:
        model = Brend
        fields = '__all__'