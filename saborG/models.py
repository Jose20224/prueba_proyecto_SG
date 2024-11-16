from django.contrib.auth.models import AbstractUser
from django.db import models

# Modelo de usuario personalizado, sin necesidad de redefinir 'groups' y 'user_permissions'
# Modelo de usuario personalizado sin redefinir 'groups' y 'user_permissions'
class User(AbstractUser):
    pass

# Modelo complemento con campos adicionales (sin grupos y permisos)
class complemento_usuarios(models.Model):
    usuario = models.ForeignKey(User, on_delete=models.CASCADE)  # Relación con User
    estado = models.CharField(
        max_length=10, 
        choices=[('Activo', 'Activo'), ('No_activo', 'No_activo')], 
        default='No_activo'
    )
    codigo_activacion = models.CharField(max_length=12, blank=True, null=True)
    primer_ves = models.BooleanField(default=False)
    informacion_nutricional = models.BooleanField(default=False)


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


class RecetaUser(models.Model):
    titulo_receta = models.CharField(max_length=50)
    ingredientes = models.CharField(max_length=200)  # Ingredientes separados por comas
    imagen_platillo = models.TextField()  # URL o base64 de la imagen
    fecha_echa = models.DateField()
    equipo_usar = models.CharField(max_length=200)  # Equipo separado por comas
    metodo_elaboracion = models.TextField()
    usuario = models.ForeignKey(User, on_delete=models.CASCADE)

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
    usuario = models.ForeignKey(User, on_delete=models.CASCADE)  # Relación con el usuario real
    receta = models.ForeignKey(RecetaUser, on_delete=models.CASCADE)

    def __str__(self):
        return f"Comentario de {self.usuario.username} en {self.receta}"

