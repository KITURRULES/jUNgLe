from django.db import models

# Create your models here.
class Schedule(models.Model):
    fname = models.CharField(max_length=100)
    lname = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=100)
    occupation = models.CharField(max_length=100)
    subject = models.CharField(max_length=100)


    def __str__(self):
        return self.fname


class  Contact(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=100)
    message = models.TextField()

    def __str__(self):
        return self.name
