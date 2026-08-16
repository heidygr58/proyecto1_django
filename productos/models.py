from django.db import models
from categorias.models import Categorias

class Producto(models.Model):
    nombre = models.CharField (max_length=100)
    precio = models.DecimalField (max_digits=10, decimal_places=2)
    imagen = models.ImageField (upload_to='productos/', blank=True, null=True)
    categoria = models.ForeignKey (Categorias, on_delete=models.CASCADE)

    def __str__(self):
        return self.nombre
