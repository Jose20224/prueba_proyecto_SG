from django.shortcuts import render,redirect
from django.urls import reverse
from django.http import HttpResponse, HttpResponseRedirect
from .service import spoonacular
from django.contrib.auth import authenticate,logout,login as auth_login
from .models import User,complemento_usuarios,Dieta,TipComida,UserIntolerancia,Userdieta,Intolerancia,ComentarioReceta
from django.shortcuts import get_object_or_404
from django.core.mail import send_mail
from django.conf import settings
from django.db import IntegrityError


import datetime
from django.contrib.auth.hashers import make_password
import string
import random
# Create your views here.

from django.contrib import messages

import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST

from django.core.mail import EmailMultiAlternatives
from django.template.loader import render_to_string

from django.contrib.auth.decorators import login_required
from django.utils.timezone import now




# Almacén temporal para códigos de recuperación
codigos_recuperacion = {}





def index(request):
    
    return render(request,'saborG/index.html')


def index_logiado(request):

    tipo_comida = TipComida.objects.all()
    dietas = Dieta.objects.all()
    
    receta = spoonacular.obtener_recetas_random()



    return render(request,'saborG/index_logiado.html',{'dieta':dietas,'randomR':receta,'tipo_comida':tipo_comida})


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
                return HttpResponseRedirect(reverse("principal"))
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


            subject = 'Código de Verificación'
            # Mensaje en texto plano (opcional como fallback para clientes que no aceptan HTML)
            message = f'Para confirmar tu correo electrónico se ha mandado un codigo'
            
            # Dirección de origen del correo
            email_from = settings.EMAIL_HOST_USER
            
            # Renderizar el contenido HTML
            html_content = render_to_string('saborG/correos/email_template.html', {'codigo': codigo_activacion})
            
            # Lista de destinatarios
            recipient_list = [email]
            
            # Enviar el correo con contenido HTML
            send_mail(
                subject,
                message,  # Mensaje en texto plano
                email_from,
                recipient_list,
                html_message=html_content  # Contenido HTML
            )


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
        try:
           
            user = User.objects.get(username=username)
            compl = complemento_usuarios.objects.get(usuario_id = user.id)
         
            if compl.codigo_activacion == codigo_ingresado:
                
                compl.estado = 'Activo'
                user.save()
                compl.save()
               
                auth_login(request, user)
                return redirect('principal')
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



from django.core.files.storage import default_storage
import os

def perfil(request):
    if request.method == 'POST':
        usuario = request.user
        complemento = complemento_usuarios.objects.get(usuario=usuario)

        # Procesar cambios en nombre y contraseña
        nuevo_nombre = request.POST.get("nuevo_nombre", "").strip()
        nueva_contraseña = request.POST.get("nueva_contrasena", "").strip()

        if nuevo_nombre:
            usuario.username = nuevo_nombre
        if nueva_contraseña:
            usuario.set_password(nueva_contraseña)
        
        usuario.save()  # Guardar cambios en el usuario

        # Procesar imagen de perfil
        imagen = request.FILES.get('imagen')  # Recuperar la imagen subida
        if imagen:
            # Eliminar imagen anterior si existe
            if complemento.imagen_perfil:
                if default_storage.exists(complemento.imagen_perfil.path):
                    os.remove(complemento.imagen_perfil.path)

            # Guardar la nueva imagen
            complemento.imagen_perfil = imagen

        complemento.save()  # Guardar cambios en complemento_usuarios

        # Procesar las dietas seleccionadas
        nuevas_dietas = request.POST.getlist('dietas')
        Userdieta.objects.filter(usuario=usuario).delete()  # Limpiar dietas anteriores
        for dieta_id in nuevas_dietas:
            Userdieta.objects.create(usuario=usuario, dieta_id=dieta_id)

        # Procesar las intolerancias seleccionadas
        nuevas_intolerancias = request.POST.getlist('intolerancias')
        UserIntolerancia.objects.filter(usuario=usuario).delete()  # Limpiar intolerancias anteriores
        for intolerancia_id in nuevas_intolerancias:
            UserIntolerancia.objects.create(usuario=usuario, intolerancia_id=intolerancia_id)

        messages.success(request, "Perfil actualizado con éxito.")
        return redirect('perfil')

    else:
        usuario = request.user
        complemento = complemento_usuarios.objects.get(usuario=usuario)
        dieta_id = Userdieta.objects.filter(usuario=usuario).values_list('dieta_id', flat=True)
        intolerancia_id = UserIntolerancia.objects.filter(usuario=usuario).values_list('intolerancia_id', flat=True)
        dietas = Dieta.objects.all()
        intolerancias = Intolerancia.objects.all()
        
        recetas_seguidas = request.session.get('recetas_seguidas', [])

        return render(
            request,
            'saborG/perfil.html',
            {
                'usuariodato': usuario,
                'complemento': complemento,
                'dieta_id': list(dieta_id),
                'dietas': dietas,
                'intolerancia_id': list(intolerancia_id),
                'intolerancias': intolerancias,
                'recetas_seguidas': recetas_seguidas,
            }
        )




def recuperar_cuenta(request,val):

    if request.method == 'POST':
        ema = request.POST.get('email')

        usuario = User.objects.filter(email = ema)
        if usuario != None:
            subject = 'Código de Verificación'
                # Mensaje en texto plano (opcional como fallback para clientes que no aceptan HTML)
            message = f'A solicitado su nombre de usuario'
            
                    # Dirección de origen del correo
            email_from = settings.EMAIL_HOST_USER
                    
                    # Renderizar el contenido HTML
            html_content = render_to_string('saborG/correos/correo_recuperacion.html', {'user': usuario})
                    
                    # Lista de destinatarios
            recipient_list = [ema]
                    
                    # Enviar el correo con contenido HTML
            send_mail(
                        subject,
                        message,  # Mensaje en texto plano
                        email_from,
                        recipient_list,
                        html_message=html_content  # Contenido HTML
                    )

    return render(request,'saborG/codigo.html',{'val':val})



def recuperar_contra(request):
   
   if request.method == 'POST':
        
        correo = request.POST.get('email')
        paswor = request.POST.get('confirm-password')
        

        caracteres = string.ascii_letters + string.digits
        codigo = "".join(random.choice(caracteres) for i in range(8))
            
        tiempo_expiracion = datetime.datetime.now() + datetime.timedelta(minutes=20)
        codigos_recuperacion[codigo] = tiempo_expiracion

        nombre = User.objects.filter(email=correo)

        subject = 'Código de Verificación'
                # Mensaje en texto plano (opcional como fallback para clientes que no aceptan HTML)
        message = f'Su codigo para poder cambiar su contraseña es el siguente {codigo} \n  Este codigo es valido solo por 20 minutos'
        
                # Dirección de origen del correo
        email_from = settings.EMAIL_HOST_USER
                
                # Renderizar el contenido HTML
        html_content = render_to_string('saborG/correos/correo_recuperacion.html', {'codigo': codigo,'nombre':nombre})
                
                # Lista de destinatarios
        recipient_list = [correo]
                
                # Enviar el correo con contenido HTML
        send_mail(
                    subject,
                    message,  # Mensaje en texto plano
                    email_from,
                    recipient_list,
                    html_message=html_content  # Contenido HTML
                )


        return render(request,'saborG/codigo.html',{'correo':correo,'pawor':paswor})

   else:

        return render(request,'saborG/recuperar_contra.html')



def codigo(request):

    if request.method == 'POST':
        codi = request.POST.get('codigo')
        correo = request.POST.get('correo')
        pasw = request.POST.get('pass')


        if codi in codigos_recuperacion:
            if datetime.datetime.now() <= codigos_recuperacion[codi]:

            
                usuario = User.objects.get(email=correo)
                usuario.password = make_password(pasw)  # Encripta y actualiza la contraseña
                usuario.save()

                # Eliminar el código después de su uso
                del codigos_recuperacion[codi]
                
                mesaje = 'Su contraseña ha sido cambiada exitosamente'
                return redirect('login')
            
            else:
                # Eliminar el código si ha expirado
                del codigos_recuperacion[codi]
                mensaje = 'El codigo a expirado'
                return redirect('recuperar_contra')
    else:
        return render(request,'saborG/codigo.html')

   


def Buscar_recetas(request):

    valor = spoonacular.obtener_recetas_random()
    return render(request,'saborG/Buscar_recetas.html',{'valor':valor})



def mi_lista(request):
    # Recuperar las recetas seguidas desde la sesión
    recetas_seguidas = request.session.get('recetas_seguidas', [])

    # Pasar las recetas seguidas a la plantilla
    return render(request, 'saborG/mi_lista.html', {'recetas_seguidas': recetas_seguidas})



def recetas(request, i):
    receta_encontrada = componer_datos(i)

    if receta_encontrada is None:
        return redirect('index_logiado', {'mensaje': 'Receta no encontrada'})
    else:
        # Obtener las recetas seguidas desde la sesión del usuario
        recetas_seguidas = request.session.get('recetas_seguidas', [])
        
        # Crear una lista de receta_ids seguidas
        receta_ids_seguidas = [receta['receta_id'] for receta in recetas_seguidas]
        
        comentarios = ComentarioReceta.objects.filter(receta=i).order_by('-fecha_comentario')

        # Pasar la receta encontrada y la lista de receta_ids_seguidas al contexto
        return render(request, 'saborG/recetas.html', {
            'receta': receta_encontrada,
            'receta_id': i,
            'receta_ids_seguidas': receta_ids_seguidas,
            'comentarios': comentarios,
        })



def componer_datos(id):

    data = spoonacular.obtener_receta_por_id(id)

    if not data or len(data) == 0:
        print("No hay datos disponibles.")
        return None

    receta = data[0]


    # Información general
    informacion_general = {
        "nombre": receta.get("title"),
        "imagen": receta.get("image","No disponible"),
        "tiempo_preparacion": receta.get("preparationMinutes"),
        "tiempo_coccion": receta.get("cookingMinutes"),
        "dificultad": "Fácil" if receta.get("healthScore") > 30 else "Media",
        "porciones": receta.get("servings"),
    }
    
     # Ingredientes
    ingredientes = [
        {
            "nombre": ing.get("name"),
            "cantidad": ing["measures"]["metric"]["amount"],
            "unidad": ing["measures"]["metric"]["unitLong"],
        }
        for ing in receta.get("extendedIngredients", [])
    ]

    # Dietas
    dietas = receta.get("diets", [])
    if isinstance(dietas, str):  # Si es un string separado por comas
        dietas = [dieta.strip() for dieta in dietas.split(",")]

    # Intolerancias
    intolerancias = {
        "vegetariano": receta.get("vegetarian"),
        "vegano": receta.get("vegan"),
        "sin_gluten": receta.get("glutenFree"),
        "sin_lactosa": receta.get("dairyFree"),
    }

    # Información Nutricional
    informacion_nutricional = {
        "calorias": receta.get("summary"),
        "health_score": receta.get("healthScore"),
        "precio": receta.get("pricePerServing"),
    }

    # Equipos necesarios
    equipos_necesarios = [inst.get("name") for inst in receta.get("analyzedInstructions", [])]

    # Instrucciones
    instrucciones = [
        step.get("step") for instruction in receta.get("analyzedInstructions", []) for step in instruction.get("steps", [])
    ]

    return {
        "Informacion_General": informacion_general,
        "Ingredientes": ingredientes,
        "Dietas": dietas,
        "Intolerancias": intolerancias,
        "Informacion_Nutricional": informacion_nutricional,
        "Equipos_Necesarios": equipos_necesarios,
        "Instrucciones": instrucciones,
    }
    


def toggle_follow_recipe(request, id_receta):
    """
    Permite a un usuario seguir o dejar de seguir una receta y la guarda en la sesión del usuario.
    """
    if not request.user.is_authenticated:
        return redirect("login")  # Redirigir a la página de inicio de sesión si el usuario no está autenticado

    ima = request.POST.get('imagen')
    nomb = request.POST.get('nombre_receta')

    # Obtener las recetas seguidas desde la sesión
    recetas_seguidas = request.session.get('recetas_seguidas', [])

    # Buscar si la receta ya está en la lista de seguidas
    receta_existente = next((receta for receta in recetas_seguidas if receta['receta_id'] == id_receta), None)

    if receta_existente:
        # Si la receta ya está seguida, eliminarla (dejar de seguir)
        recetas_seguidas = [receta for receta in recetas_seguidas if receta['receta_id'] != id_receta]
    else:
        # Si no está seguida, agregarla a la lista
        nueva_receta = {
            'receta_id': id_receta,
            'nombre_receta': nomb,
            'url_imagen': ima,
            #agregar fecha
        }
        recetas_seguidas.append(nueva_receta)

    # Guardar la lista actualizada en la sesión
    request.session['recetas_seguidas'] = recetas_seguidas

    return redirect("recetas", i=id_receta)



@login_required
@require_POST
def agregar_comentario(request):
    try:
        data = json.loads(request.body)
        contenido = data.get("contenido")
        receta_id = data.get("receta_id")

        if not contenido or not receta_id:
            return JsonResponse({"error": "Datos inválidos"}, status=400)

        comentario = ComentarioReceta.objects.create(
            contenido_comentario=contenido,
            usuario=request.user,
            receta=receta_id,
            fecha_comentario=now(),
        )

        return JsonResponse({
            "nombre": comentario.usuario.username,
            "contenido": comentario.contenido_comentario,
            "fecha": comentario.fecha_comentario.strftime("%Y-%m-%d %H:%M:%S"),
        })

    except Exception as e:
        return JsonResponse({"error": str(e)}, status=500)
