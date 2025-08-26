from django.db import models

class Flight(models.Model):
    FLIGHT_TYPE_CHOICES = [
        ('Nacional', 'Nacional'),
        ('Internacional', 'Internacional'),
    ]

    nombre = models.CharField(max_length=100)
    tipo = models.CharField(max_length=20, choices=FLIGHT_TYPE_CHOICES)
    precio = models.IntegerField()
    imagen = models.ImageField(upload_to='flights/', blank=True, null=True)
    status = models.CharField(max_length=50, default='On Time')

    def __str__(self):
        return self.nombre
