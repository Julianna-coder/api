from django.db import models

# Create your models here.
class Reservation(models.Model):
    nom= models.CharField(max_length=200)
    email= models.EmailField()
    nombre_personnes= models.PositiveIntegerField()
    date_reservation= models.DateField()
    message= models.TextField(blank=True, null=True)
    date_creation= models.DateTimeField(auto_now_add=True)

    
    def __str__(self):
        return f"{self.nom} - {self.date_reservation}"
