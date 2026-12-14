from django.db import models
from django.core.validators import MinValidator, MaxValueliador
from decimal import Decimal


# ---------- Modelo Categoría ----------
class Alumno(models.Model):
    rut =  models.CharField(max_length=12,unique=True,null=False)
    nombres = models.CharField(max_length=100,null=False)
    apellidos = models.CharField(max_length=100,null=False)
    email = models.CharField(max_length=100,null=False)
    carrera = models.CharField(max_length=100,null=False)

    class Meta:
        verbose_name_plural = 'Alumnos'
        ordering = ('nombre')


    def __str__(self):
        return f"{self.rut} ${self.nombre}"


class AsignaturaSemestre (models.Model):
    codigo = models.CharField(max_length=10,unique=True)
    nombre = models.CharField(max_length=100,null=False)
    semestre = models.CharField(max_length=6,null=False)
    nota_final = models.DecimalField (null=False , max_digits=2,decimal_places=1, validators = [ MinValidator(Decimal('4.0')),(MaxValueliador('7.0'))]),
    alumno = models.ForeignKey(Alumno,on_delete=models.CASCADE)

    class Meta:
        verbose_name_plural = 'Asignatura Semestre'
        ordering = ('nombre')

        def __str__(self):
            return f"{self.codigo} ${self.nombre}"

