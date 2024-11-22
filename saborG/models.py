from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    pass

class complemento_usuarios(models.Model):
    usuario = models.OneToOneField(User, on_delete=models.CASCADE)  # Relación con User
    estado = models.CharField(
        max_length=10, 
        choices=[('Activo', 'Activo'), ('No_activo', 'No_activo')], 
        default='No_activo'
    )
    codigo_activacion = models.CharField(max_length=12, blank=True, null=True)
    primer_ves = models.BooleanField(default=False)
    informacion_nutricional = models.BooleanField(default=False)
    imagen_perfil = models.ImageField(upload_to='perfiles/', blank=True, null=True)  # Campo para imagen

    def __str__(self):
        return f"{self.usuario.username} - {self.estado}"


class Intolerancia(models.Model):
    tipo_intolerancia = models.CharField(max_length=120)
    descripcion = models.CharField(max_length=255)

    def __str__(self):
        return self.tipo_intolerancia

class Dieta(models.Model):
    tipo_dieta = models.CharField(max_length=120)
    descripcion = models.CharField(max_length=255)

    def __str__(self):
        return self.tipo_dieta
    

class Cuisines(models.Model):
    tipo_cuisine = models.CharField(max_length=120)
    descripcion = models.CharField(max_length=255)

    def __str__(self):
        return self.tipo_cuisine


class UserCuisines(models.Model):
    usuario = models.ForeignKey(User, on_delete=models.CASCADE)
    cuisine = models.ForeignKey(Cuisines, on_delete=models.CASCADE)

    class Meta:
        unique_together = ('usuario', 'cuisine')


class TipComida(models.Model):
    tipo_comida = models.CharField(max_length=120)
    descripcion = models.CharField(max_length=255)

    def __str__(self):
        return self.tipo_comida

class UserIntolerancia(models.Model):
    usuario = models.ForeignKey(User, on_delete=models.CASCADE)
    intolerancia = models.ForeignKey(Intolerancia, on_delete=models.CASCADE)

    class Meta:
        unique_together = ('usuario', 'intolerancia')

class Userdieta(models.Model):
    usuario = models.ForeignKey(User, on_delete=models.CASCADE)
    dieta = models.ForeignKey(Dieta, on_delete=models.CASCADE)

    class Meta:
        unique_together = ('usuario', 'dieta')


class ComentarioReceta(models.Model):
    fecha_comentario = models.DateField(auto_now_add=True)  # Fecha automática al crear el comentario
    contenido_comentario = models.CharField(max_length=180)
    usuario = models.ForeignKey(User, on_delete=models.CASCADE)  # Relación con el usuario real
    receta = models.IntegerField()  # Almacena el valor numérico de la receta

    def __str__(self):
        return f"Comentario de {self.usuario.username} en la receta ID {self.receta}"


class CalendarioReceta(models.Model):
    usuario = models.ForeignKey(User, on_delete=models.CASCADE)
    receta_id = models.IntegerField()  # ID de la receta que sigue
    nombre_receta = models.CharField(max_length=255)
    imagen_receta = models.URLField()
    fecha_programada = models.DateField()  # Fecha en el calendario
    hora_programada = models.TimeField(null=True, blank=True)  # Hora opcional

    def __str__(self):
        return f"{self.nombre_receta} - {self.fecha_programada} ({self.usuario.username})"



class RecetaSeguida(models.Model):
    usuario = models.ForeignKey(User, on_delete=models.CASCADE, related_name="recetas_seguidas")
    receta_id = models.IntegerField() 
    nombre_receta = models.CharField(max_length=255)
    url_imagen = models.URLField(blank=True, null=True)
    fecha_seguida = models.DateTimeField(auto_now_add=True)
    Favorita = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.usuario.username} sigue {self.nombre_receta}"
