from django.db import models

# Mechanical Workshop ke Assets ka table
class Asset(models.Model):
    # Machine ya Tool ka naam
    name = models.CharField(max_length=100, null=True, blank=True)

    make= models.CharField(max_length=50, null=True, blank=True)

    model= models.CharField(max_length=50, null=True, blank=True) 
 
    registration_no=models.CharField(max_length=10 , unique=True , null=True)
    
    # Category (Mechanical, Electrical, etc.)
    category = models.CharField(max_length=50) 
    
    # Kab kharida gaya
    purchase_date = models.DateField(null=True, blank=True)

    maintenance_date = models.DateField(null=True, blank=True)
    
    # Machine ki current condition
    status = models.CharField(max_length=20, default='Active')

    # Ye function Admin panel mein object ka naam dikhane ke liye hai
    def __str__(self):
        return self.name