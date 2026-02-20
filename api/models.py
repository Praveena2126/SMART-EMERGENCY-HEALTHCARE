from django.db import models

# Create your models here.from django.db import models

# Donor Model
class Donor(models.Model):
    name = models.CharField(max_length=100)
    blood_group = models.CharField(max_length=10)
    phone = models.CharField(max_length=15)
    location = models.CharField(max_length=200)

    def __str__(self):
        return self.name

# Camp Model
class Camp(models.Model):
    name = models.CharField(max_length=100)
    address = models.TextField()
    date = models.DateField()

    def __str__(self):
        return self.name

