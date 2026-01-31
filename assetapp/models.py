from django.db import models


class Asset(models.Model):
    name = models.CharField(max_length=100, null=True, blank=True)
    make= models.CharField(max_length=50, null=True, blank=True)
    model= models.CharField(max_length=50, null=True, blank=True) 
    registration_no=models.CharField(max_length=10 , unique=True , null=True)
    category = models.CharField(max_length=50) 
    purchase_date = models.DateField(null=True, blank=True)
    maintenance_date = models.DateField(null=True, blank=True)
    status = models.CharField(max_length=20, default='Active')
    
    
    def __str__(self):
        return self.name