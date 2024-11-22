from .models import Userdieta,Intolerancia,ComentarioReceta,CalendarioReceta,RecetaSeguida
from .models import User,complemento_usuarios,Dieta,TipComida,UserIntolerancia
from django.http import  HttpResponseRedirect

from django.contrib.auth import authenticate,logout,login as auth_login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.hashers import make_password

from django.core.files.storage import default_storage
from django.views.decorators.http import require_POST
from django.views.decorators.csrf import csrf_exempt

from django.template.loader import render_to_string
from django.shortcuts import get_object_or_404
from django.shortcuts import render,redirect

from django.core.mail import send_mail
from django.utils.timezone import now
from django.db import IntegrityError

from django.http import JsonResponse
from django.contrib import messages
from .service import spoonacular

from django.conf import settings
from django.urls import reverse

import datetime
import string
import random

import os
import json

# Almacén temporal para códigos de recuperación
codigos_recuperacion = {}


def index(request):
    
    return render(request,'saborG/index.html')

@login_required
def index_logiado(request):

    tipo_comida = TipComida.objects.all()
    dietas = Dieta.objects.all()    
    receta = spoonacular.obtener_recetas_random()

    return render(request,'saborG/index_logiado.html',{'dieta':dietas,'randomR':receta,'tipo_comida':tipo_comida})


def login(request):
    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        password = request.POST.get("password", "").strip()

        # Verificar si el usuario existe
        try:
            userr = User.objects.get(username=username)
        except User.DoesNotExist:
            return redirect("login")  # Redirigir al login si el usuario no existe.

        # Comprobar autenticación
        user = authenticate(request, username=username, password=password)
        
        # Verificar el estado del usuario en complemento_usuarios
        try:
            activo = complemento_usuarios.objects.get(usuario_id=userr.id)
        except complemento_usuarios.DoesNotExist:
            return render(request, "saborG/login.html", {
                "message": "Error al verificar el estado del usuario."
            })

        if user is not None:
            if activo.estado == 'Activo':  # Si el usuario está activo
                auth_login(request, user)  # Iniciar sesión
                return HttpResponseRedirect(reverse("principal"))
            else:  # Si no está activo
                return render(request, 'saborG/confirmar_codigo.html', {
                    "username": username
                })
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
            "message": "The email is already registered."
            })
        
        if User.objects.filter(username=username).exists():
            return render(request, "saborG/registrarse.html", {
            "message": "Username is already registered."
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


            subject = 'Verification Code'
            # Mensaje en texto plano (opcional como fallback para clientes que no aceptan HTML)
            message = f'To confirm your email, a code has been sent'
            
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
                    "message": "The activation code is invalid. Please try again."
                ,'username':username})

        except User.DoesNotExist:
            
            return render(request, 'saborG/confirmar_codigo.html', {
                "message": "The user does not exist. Please verify the username."
            })

   
    else:
        return render(request, 'saborG/confirmar_codigo.html')




@login_required
def perfil(request):
    if request.method == 'POST':
        usuario = request.user
        complemento = complemento_usuarios.objects.get(usuario=usuario)

        # Procesar cambios en nombre y contraseña
        nuevo_nombre = request.POST.get("nuevo_nombre", "").strip()
        nueva_contraseña = request.POST.get("nueva_contrasena", "").strip()

        mensaje_nombre_existente = None

        if nuevo_nombre and nuevo_nombre != usuario.username:
            if User.objects.filter(username=nuevo_nombre).exists():
                mensaje_nombre_existente = "The username already exists. Please choose another."
            else:
                usuario.username = nuevo_nombre

        if nueva_contraseña:
            usuario.set_password(nueva_contraseña)

        usuario.save()

        # Procesar imagen de perfil
        imagen = request.FILES.get('imagen')
        if imagen:
            if complemento.imagen_perfil and default_storage.exists(complemento.imagen_perfil.path):
                os.remove(complemento.imagen_perfil.path)
            complemento.imagen_perfil = imagen

        complemento.save()

        # Procesar las dietas seleccionadas
        nuevas_dietas = request.POST.getlist('dietas')
        Userdieta.objects.filter(usuario=usuario).delete()
        for dieta_id in nuevas_dietas:
            Userdieta.objects.create(usuario=usuario, dieta_id=dieta_id)

        # Procesar las intolerancias seleccionadas
        nuevas_intolerancias = request.POST.getlist('intolerancias')
        UserIntolerancia.objects.filter(usuario=usuario).delete()
        for intolerancia_id in nuevas_intolerancias:
            UserIntolerancia.objects.create(usuario=usuario, intolerancia_id=intolerancia_id)

        # Enviar mensajes según el resultado
        if mensaje_nombre_existente:
            messages.error(request, mensaje_nombre_existente)
        else:
            messages.success(request, "Successfully updated profile.")

        return redirect('perfil')

    else:
        usuario = request.user
        complemento = complemento_usuarios.objects.get(usuario=usuario)
        dieta_id = Userdieta.objects.filter(usuario=usuario).values_list('dieta_id', flat=True)
        intolerancia_id = UserIntolerancia.objects.filter(usuario=usuario).values_list('intolerancia_id', flat=True)
        dietas = Dieta.objects.all()
        intolerancias = Intolerancia.objects.all()

        # Recuperar recetas seguidas desde el modelo
        recetas_seguidas = RecetaSeguida.objects.filter(usuario=usuario)

        recetas_recientes = RecetaSeguida.objects.filter(usuario=request.user).order_by('-fecha_seguida')[:3]

        # Obtener el plan de comidas del usuario actual
        plan_actual = CalendarioReceta.objects.filter(usuario=request.user).order_by('fecha_programada', 'hora_programada')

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
                'plan_actual': plan_actual,
                'recetas_recientes': recetas_recientes,
            }
        )

def recuperar_cuenta(request, val):
        
        return render(request, 'saborG/recuperar_cuenta.html', {'val': val})


@require_POST
def enviar_nombre(request):
    ema = request.POST.get('email')
    valor = request.POST.get('valor')
        # Verificar si el usuario existe
    usuario = User.objects.filter(email=ema) # Obtiene el primer usuario con ese correo
    if usuario:
        subject = 'Verification Code'
        message = f'You asked for your username.'
        email_from = settings.EMAIL_HOST_USER

            # Renderizar el contenido HTML
        html_content = render_to_string(
                'saborG/correos/recuperar.html', 
                {'user': usuario}  # Pasar el nombre de usuario
            )

        recipient_list = [ema]

            # Enviar el correo
        send_mail(
                subject,
                message,
                email_from,
                recipient_list,
                html_message=html_content
            )

        return HttpResponseRedirect(reverse("login"))  # Redirigir a la página de inicio de sesión
    else:
        return render(request, 'saborG/recuperar_cuenta.html', {
                
                'error': 'A user was not found with that email.',  # Mensaje de error
            'val':valor}) 



def recuperar_contra(request):
   
   if request.method == 'POST':
        
        correo = request.POST.get('email')
        paswor = request.POST.get('confirm-password')
        
        if not User.objects.filter(email=correo).exists():
            # Si el correo no existe, redirigir a la página de recuperación con un mensaje de error
            return render(request, 'saborG/recuperar_contra.html', {
                'error': 'El correo electrónico no está registrado. Por favor, verifica la dirección e inténtalo de nuevo.'
            })


        caracteres = string.ascii_letters + string.digits
        codigo = "".join(random.choice(caracteres) for i in range(8))
            
        tiempo_expiracion = datetime.datetime.now() + datetime.timedelta(minutes=20)
        codigos_recuperacion[codigo] = tiempo_expiracion

        nombre = User.objects.filter(email=correo)

        subject = 'Verification Code'
                # Mensaje en texto plano (opcional como fallback para clientes que no aceptan HTML)
        message = f'Your code to be able to change your password, {codigo} \n  This code is valid only for 20 minutes'
        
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
                
                
                return redirect('login')
            
            else:
                # Eliminar el código si ha expirado
                del codigos_recuperacion[codi]
                
                return redirect('recuperar_contra')
    else:
        return render(request,'saborG/codigo.html')

   


def Buscar_recetas(request):

    valor = spoonacular.obtener_recetas_random()
    return render(request,'saborG/Buscar_recetas.html',{'valor':valor})

@login_required
def obtener_filtros_usuario(usuario):
    """
    Obtiene las dietas e intolerancias asociadas al usuario.
    Devuelve dos listas: una con las dietas y otra con las intolerancias.
    """
    # Obtener dietas del usuario
    dietas_usuario = Userdieta.objects.filter(usuario=usuario)
    dietas = [dieta.dieta.tipo_dieta for dieta in dietas_usuario]

    # Obtener intolerancias del usuario
    intolerancias_usuario = UserIntolerancia.objects.filter(usuario=usuario)
    intolerancias = [intolerancia.intolerancia.tipo_intolerancia for intolerancia in intolerancias_usuario]

    return dietas, intolerancias



@login_required
def Buscar_recetas_login(request):

    comad = request.GET.get('fil_hide')

    if comad == 'comida':
    
        filtros = request.GET.getlist('categoria')  # Obtiene las categorías seleccionadas
        if filtros:
            recetas = spoonacular.obtener_recetas_filtradas_comida(filtros)  # Llama a la función para filtrar recetas
        else:
            recetas = spoonacular.obtener_recetas_random()  # Si no hay filtros, retorna una lista vacía o un mensaje predeterminado

        return render(request, 'saborG/Buscar_recetas.html', {"valor": recetas})
    
    elif comad == 'dieta':
        dietas_seleccionadas = request.GET.getlist('categoria')
        if dietas_seleccionadas:
        
            recetas = spoonacular.obtener_recetas_filtradas_por_dieta(dietas_seleccionadas)
        else:
            recetas = spoonacular.obtener_recetas_random()

        return render(request, 'saborG/Buscar_recetas.html', {"valor": recetas})
    else:


        # Obtener el usuario actual
        usuario = request.user

        # Obtener las dietas e intolerancias del usuario
        dietas, intolerancias = obtener_filtros_usuario(usuario)

        # Si hay filtros (dietas o intolerancias), hacer la búsqueda filtrada
        if dietas or intolerancias:
            recetas = spoonacular.obtener_recetas_filtradas_por_usuario(dietas, intolerancias)
        else:
            # Si no hay filtros, hacer una búsqueda aleatoria
            recetas = spoonacular.obtener_recetas_filtradas_por_usuario([], [])

    # Renderizar la plantilla con las recetas obtenidas

        return render(request, 'saborG/Buscar_recetas.html', {"valor": recetas})
    

@login_required
def mi_lista(request):
    # Recuperar las recetas seguidas del usuario autenticado desde el modelo RecetaSeguida
    recetas_seguidas = RecetaSeguida.objects.filter(usuario=request.user)

    # Pasar las recetas seguidas a la plantilla
    return render(request, 'saborG/mi_lista.html', {'recetas_seguidas': recetas_seguidas})


def recetas(request, i):
    # Componer datos de la receta (esto debería devolver información sobre la receta basada en `i`)
    receta_encontrada = componer_datos(i)

    if receta_encontrada is None:
        return redirect('index_logiado', {'mensaje': 'Receta no encontrada'})

    # Inicializar `receta_seguida` como None por defecto
    receta_seguida = None

    # Si el usuario está autenticado, buscar si sigue la receta
    if request.user.is_authenticated:
        receta_seguida = RecetaSeguida.objects.filter(usuario=request.user, receta_id=i).first()

    # Comentarios relacionados con la receta
    comentarios = ComentarioReceta.objects.filter(receta=i).order_by('-fecha_comentario')

    # Contexto para la plantilla
    return render(request, 'saborG/recetas.html', {
        'receta': receta_encontrada,
        'receta_id': i,
        'receta_seguida': receta_seguida,  # Será None para usuarios no logueados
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
    


@login_required
def toggle_follow_recipe(request, id_receta):
    """
    Permite a un usuario seguir o dejar de seguir una receta y la guarda en la base de datos.
    """
    if not request.user.is_authenticated:
        return redirect("login")  # Redirigir a la página de inicio de sesión si el usuario no está autenticado

    ima = request.POST.get('imagen')
    nomb = request.POST.get('nombre_receta')

    # Verificar si el usuario ya sigue esta receta
    receta_seguida = RecetaSeguida.objects.filter(usuario=request.user, receta_id=id_receta).first()

    if receta_seguida:
        # Si ya la sigue, eliminar la relación (dejar de seguir)
        receta_seguida.delete()
    else:
        # Crear una nueva entrada en la base de datos para seguir la receta
        nueva_receta = RecetaSeguida(
            usuario=request.user,
            receta_id=id_receta,
            nombre_receta=nomb,
            url_imagen=ima,
        )
        nueva_receta.save()

    # Redirigir a la página de recetas (modifica "recetas" según tu URL)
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



@login_required
def verificar_primer_ves(request):
    try:
        # Obtiene el registro del complemento del usuario actual
        complemento = complemento_usuarios.objects.get(usuario=request.user)
        varible_primeraves = complemento.primer_ves
        complemento.primer_ves = True
        complemento.save()
        return JsonResponse({"primer_ves": varible_primeraves})
    except complemento_usuarios.DoesNotExist:
        return JsonResponse({"error": "Usuario no tiene datos de complemento"}, status=404)


@login_required
def crear_plan_comida(request):
    if request.method == 'POST':
        usuario = request.user
        receta_id = request.POST.get('receta_id')
        nombre_receta = request.POST.get('nombre_receta')
        imagen_receta = request.POST.get('imagen_receta')
        fecha_programada = request.POST.get('fecha_programada')
        hora_programada = request.POST.get('hora_programada') or None

        # Guardar en el modelo CalendarioReceta
        CalendarioReceta.objects.create(
            usuario=usuario,
            receta_id=receta_id,
            nombre_receta=nombre_receta,
            imagen_receta=imagen_receta,
            fecha_programada=fecha_programada,
            hora_programada=hora_programada,
        )
        return redirect('perfil')
    

@login_required
def eliminar_plan_comida(request, id):
    try:
        plan = CalendarioReceta.objects.get(id=id, usuario=request.user)
        plan.delete()
    except CalendarioReceta.DoesNotExist:
        pass
    return redirect('perfil')



@csrf_exempt
@login_required
def favorito_receta(request):
    if request.method == "POST" and request.user.is_authenticated:
        data = json.loads(request.body)
        receta_id = data.get("receta_id")
        favorita = data.get("favorita")

        receta = get_object_or_404(RecetaSeguida, usuario=request.user, receta_id=receta_id)
        receta.Favorita = favorita
        receta.save()

        return JsonResponse({
            "success": True,
            "favorita": receta.Favorita,
            "receta_id": receta.receta_id,
            "nombre_receta": receta.nombre_receta,
            "url_imagen": receta.url_imagen,
        })

    return JsonResponse({"success": False}, status=400)
