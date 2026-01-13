from django.db import models


class Phone(models.Model):
    brend = models.CharField(max_length=50,default="Unknown")
    model = models.CharField(max_length=50, default="Unknown")
    color = models.CharField(max_length=50, default="Unknown")
    OS = models.CharField(max_length=50, default="Unknown")
    size = models.IntegerField(default=0.0)
    grams = models.CharField(max_length=50, default="Unknown")
    processor = models.CharField(max_length=50, default="Unknown")
    storage = models.CharField(max_length=50, default="Unknown")
    ram = models.CharField(max_length=50, default="Unknown")
    battery = models.CharField(max_length=50, default="Unknown")
    camera = models.CharField(max_length=50, default="Unknown")
    connectivity = models.CharField(max_length=50, default="Unknown")
    year = models.IntegerField(default=2020)
    prise = models.CharField(max_length=50, default="Unknown")
    is_available = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    cover = models.ImageField(upload_to='cover/', blank=True, null=True)