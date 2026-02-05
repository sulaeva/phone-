from django.db import models

class Author(models.Model):
    name = models.CharField(max_length=50)
    year = models.IntegerField()

    def __str__(self):
        return f"{self.name} (ID: {self.id})"


class Book(models.Model):
    author = models.ForeignKey(Author, on_delete=models.CASCADE)
    title = models.CharField(max_length=50)
    year = models.IntegerField()
    img = models.ImageField(upload_to='book_img')


