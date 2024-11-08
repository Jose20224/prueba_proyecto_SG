from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    pass

class Usuario(models.Model):
    nombre = models.CharField(max_length=50)
    correo_electronico = models.EmailField(max_length=80, unique=True)
    password = models.CharField(max_length=160)
    estado = models.CharField(max_length=10, choices=[('Activo', 'Activo'), ('No_activo', 'No_activo')], default='No_activo')
    codigo_activacion = models.CharField(max_length=12, blank=True, null=True)
    primer_ves = models.BooleanField(default=False)
    informacion_nutricional = models.BooleanField(default=False)


class Intolerancia(models.Model):
    tipo_intolerancia = models.CharField(max_length=120)
    descripcion = models.CharField(max_length=125)

    def __str__(self):
        return self.tipo_intolerancia

class Dieta(models.Model):
    tipo_dieta = models.CharField(max_length=120)
    descripcion = models.CharField(max_length=125)

    def __str__(self):
        return self.tipo_dieta


    def __str__(self):
        return self.nombre

class UserIntolerancia(models.Model):
    usuario = models.ForeignKey(Usuario, on_delete=models.CASCADE)
    intolerancia = models.ForeignKey(Intolerancia, on_delete=models.CASCADE)

    class Meta:
        unique_together = ('usuario', 'intolerancia')

class RecetaUser(models.Model):
    titulo_receta = models.CharField(max_length=50)
    ingredientes = models.CharField(max_length=200)  # Almacena ingredientes separados por comas
    imagen_platillo = models.TextField()  # Guardar imagen como una URL o base64
    fecha_echa = models.DateField()
    equipo_usar = models.CharField(max_length=200)  # Almacena equipo separado por comas
    metodo_elaboracion = models.TextField()
    usuario = models.ForeignKey(Usuario, on_delete=models.CASCADE)

    def __str__(self):
        return self.titulo_receta

class RecetasUserDieta(models.Model):
    dieta = models.ForeignKey(Dieta, on_delete=models.CASCADE)
    receta_user = models.ForeignKey(RecetaUser, on_delete=models.CASCADE)

    class Meta:
        unique_together = ('dieta', 'receta_user')

class RecetaIntolerancia(models.Model):
    receta = models.ForeignKey(RecetaUser, on_delete=models.CASCADE)
    intolerancia = models.ForeignKey(Intolerancia, on_delete=models.CASCADE)

    class Meta:
        unique_together = ('receta', 'intolerancia')

class ComentarioReceta(models.Model):
    fecha_comentario = models.DateField()
    contenido_comentario = models.CharField(max_length=180)
    nombre_user_elaborado = models.CharField(max_length=180)
    receta = models.ForeignKey(RecetaUser, on_delete=models.CASCADE)

    def __str__(self):
        return f"Comentario de {self.nombre_user_elaborado} en {self.receta}"
