from django.db import models

class Phone (models.Model):
    name = models.CharField(max_length=100)
    proce = models.IntegerField()
    status = models.CharField(max_length=50)

def __ (self):
     return self.name    