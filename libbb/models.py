from django.db import models

# Create your models here.

class LibraryBook(models.Model):
    title = models.CharField(max_length=124)
    author = models.CharField(max_length=124)
    isbn = models.CharField(max_length=256, unique=True)
    available = models.BooleanField()

    class Meta:
        ordering = ["author"]

    def __str__(self):
        return f"{self.title} ({self.author})"


