from django.shortcuts import render,redirect
from django.urls import reverse
from django.http import HttpResponse, HttpResponseRedirect
from .service import spoonacular
from django.contrib.auth import authenticate, login, logout
from .models import User,complemento_usuarios
from django.shortcuts import get_object_or_404
from django.core.mail import send_mail
from django.conf import settings
from django.db import IntegrityError

import string
import random
# Create your views here.

def index(request):
    us = User.objects.filter(username = 'pepe')
    print(us)
    for i in us:
        print(i.id)
    
    return render(request,'saborG/index.html')



from django.contrib.auth import login as auth_login  # Cambiamos el nombre para evitar conflicto con el nombre de la vista

def login(request):
    if request.method == "POST":
        username = request.POST["username"]
        password = request.POST["password"]
        user = authenticate(request, username=username, password=password)
        userr = User.objects.get(username = username) 
        activo = complemento_usuarios.objects.get(usuario_id =userr.id)
        print(activo.estado)

        if user is not None:
            # Verificar si el usuario está activo
            if  activo.estado == 'Activo':
                auth_login(request, user)  # Usamos auth_login para evitar conflicto de nombres
                return HttpResponseRedirect(reverse("index"))
            else:
                # Si el usuario no está activo, redirigir a la página de confirmación de código
                return render(request, 'saborG/confirmar_codigo.html', {
                    "username":username })
        else:
            return render(request, "saborG/login.html", {
                "message": "Nombre de usuario y/o contraseña incorrectos."
            })
    else:
        return render(request, "saborG/login.html")




def logout_view(request):
    logout(request)
    return HttpResponseRedirect(reverse("index"))


def registrarse(request):
    if request.method == "POST":
        username = request.POST["username"]
        email = request.POST["email"]

        if User.objects.filter(email=email).exists():
            return render(request, "saborG/registrarse.html", {
            "message": "El correo electrónico ya está registrado."
            })

        # Ensure password matches confirmation
        password = request.POST["password"]
        confirmation = request.POST["confirm-password"]
        if password != confirmation:
            return render(request, "saborG/register.html", {
                "message": "Passwords must match."
            })
        
        #genera condigo de 8 digitos
        caracteres = string.ascii_letters + string.digits
        codigo_activacion = "".join(random.choice(caracteres) for i in range(8))
        print(codigo_activacion)

        # Attempt to create new user
        try:
            user = User.objects.create_user(username, email, password)
            user.save()
            us = User.objects.filter(email = email)
            
            for i in us:
                id = i.id

            complemento_usuario = complemento_usuarios(
                usuario_id = id,
                codigo_activacion = codigo_activacion
            )
            complemento_usuario.save()
        except IntegrityError:
            return render(request, "saborG/registrarse.html", {
                "message": "Username already taken."
            })
        
        return HttpResponseRedirect(reverse("login"))
    else:
        return render(request, "saborG/registrarse.html")
    


def confirmar_codigo(request):
    if request.method == 'POST':
       
        username = request.POST.get("username")
        codigo_ingresado = request.POST.get("codigo")
        print(username )
        try:
           
            user = User.objects.get(username=username)
            compl = complemento_usuarios.objects.get(usuario_id = user.id)
         
            if compl.codigo_activacion == codigo_ingresado:
                
                compl.estado = 'Activo'
                user.save()
                compl.save()
               
                auth_login(request, user)
                return redirect('index')
            else:
               
                return render(request, 'saborG/confirmar_codigo.html', {
                    "message": "El código de activación no es válido. Por favor, inténtalo de nuevo."
                ,'username':username})

        except User.DoesNotExist:
            
            return render(request, 'saborG/confirmar_codigo.html', {
                "message": "El usuario no existe. Por favor, verifica el nombre de usuario."
            })

   
    else:
        return render(request, 'saborG/confirmar_codigo.html')


# def login(request):
#     if request.method == "POST":


#         return HttpResponseRedirect(reverse('index'))

#     else:
#         return render(request,'saborG/login.html')


# def registrarse(request):

#     #genera condigo de 8 digitos
#     caracteres = string.ascii_letters + string.digits
#     Digitos8 = "".join(random.choice(caracteres) for i in range(8))
#     print(Digitos8)
#     return render(request,'saborG/registrarse.html')


def Buscar_recetas(request):

    valor = spoonacular.obtener_recetas_random()
    print(valor)
    return render(request,'saborG/Buscar_recetas.html',{'valor':valor})




def recuperar_cuenta(request,val):
    return render(request,'saborG/recuperar_cuenta.html',{'val':val})


def recuperar_contra(request):
    return render(request,'saborG/recuperar_contra.html')







def prueba(request):
    if request.method == 'POST':
        subject = 'prueba de envio de verificacion'
        message = request.POST['texto']
        destina = request.POST['gma']
        email_from = settings.EMAIL_HOST_USER
        recipient_list = [destina]
        
        send_mail(subject, message, email_from, recipient_list)
        return render(request,'saborG/index.html',{'mens':'se mando correctamente'})




def recetas(request,i):
    consulta = request.GET.get('consulta', 'pasta')  # Ejemplo de consulta
    diet = request.GET.get('diet', None)
    intolerances = request.GET.getlist('intolerances', None)
    recetas = spoonacular.buscar_recetas(consulta, diet, intolerances)
    print(i)
    return render(request,'saborG/recetas.html',{'recetas':recetas})