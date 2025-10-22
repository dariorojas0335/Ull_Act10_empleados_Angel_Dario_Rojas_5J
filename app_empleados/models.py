from django.db import models

# Create your models here.
class Empleado(models.Model):
    id = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=100)
    ap_p = models.CharField(max_length=100)
    ap_m = models.CharField(max_length=100)
    direccion = models.CharField(max_length=255)
    correo=models.EmailField(unique=True)
    puesto = models.CharField(max_length=100)
    def __str__(self):
        return f"{self.nombre} {self.apellido} - {self.puesto}"
    
    def __str__(self):
        return f'Empleado: {self.nombre} {self.ap_p} {self.ap_m}, Puesto: {self.puesto}'