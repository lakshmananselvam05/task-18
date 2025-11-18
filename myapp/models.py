from django.db import models
# Create your models here.

class student(models.Model):
    name=models.CharField()
    department=models.CharField()
    marks=models.IntegerField()
    attendance=models.IntegerField()
    year=models.IntegerField()
    city=models.CharField()
    mentor=models.CharField()
    fees_paid=models.IntegerField()

    def __str__(self):
        return self.name
    
class Book(models.Model):
    title=models.CharField()
    author=models.CharField()
    category=models.CharField()
    price=models.IntegerField()
    published_date=models.DateField()
    is_available=models.BooleanField()

    def __str__(self):
        return self.title
    