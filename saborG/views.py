from django.shortcuts import render,redirect
from django.urls import reverse
from django.http import HttpResponse, HttpResponseRedirect
from .service import spoonacular

from django.core.mail import send_mail
from django.conf import settings


import string
import random
# Create your views here.

def index(request):
    
    return render(request,'saborG/index.html')


def login(request):
    if request.method == "POST":


        return HttpResponseRedirect(reverse('index'))

    else:
        return render(request,'saborG/login.html')


def registrarse(request):

    #genera condigo de 8 digitos
    caracteres = string.ascii_letters + string.digits
    Digitos8 = "".join(random.choice(caracteres) for i in range(8))

    return render(request,'saborG/registrarse.html')



def prueba(request):
    if request.method == 'POST':
        subject = 'prueba de envio de correos'
        message = request.POST['texto']
        destina = request.POST['gma']
        email_from = settings.EMAIL_HOST_USER
        recipient_list = [destina]
        
        send_mail(subject, message, email_from, recipient_list)
        return render(request,'saborG/index.html',{'mens':'se mando correctamente'})




def recetas(request):
    consulta = request.GET.get('consulta', 'pasta')  # Ejemplo de consulta
    diet = request.GET.get('diet', None)
    intolerances = request.GET.getlist('intolerances', None)
    recetas = spoonacular.buscar_recetas(consulta, diet, intolerances)

    return render(request,'saborG/recetas.html',{'recetas':recetas})