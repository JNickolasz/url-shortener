from django.db import models

# Create your models here.

class UrlModel(models.Model):
    id = models.AutoField(primary_key=True, unique=True)
    name = models.CharField(max_length=100)
    original_url = models.URLField(blank=False)
    shortened_url = models.CharField(blank=True)
    created_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name