from . import views
from django.urls import path
from django.conf.urls.static import static
from django.conf import settings

urlpatterns =[
    path('',views.index , name='index'),
    path('principal',views.index_logiado,name='principal'),
    path('recetas/<int:i>',views.recetas,name='recetas'),
    path('login',views.login,name='login'),
    path('registrarse',views.registrarse,name='registrarse'),
    path('logout',views.logout_view,name='logout'),
    path ('mi_lista',views.mi_lista,name='mi_lista'),
    path('confirmar_codigo',views.confirmar_codigo,name='confirmar_codigo'),
    path('recuperar_contra',views.recuperar_contra,name='recuperar_contra'),
    path('recuperar_cuenta/<str:val>',views.recuperar_cuenta,name='recuperar_cuenta'),
    path('enviar_nombre',views.enviar_nombre,name='enviar_nombre'),
    path('Buscar_recetas',views.Buscar_recetas,name='Buscar_recetas'),
    
    path('perfil',views.perfil,name='perfil'),
    path('codigo',views.codigo,name='codigo'),
    path("toggle_follow_recipe/<int:id_receta>", views.toggle_follow_recipe, name="toggle_follow_recipe"),
    path('agregar-comentario/', views.agregar_comentario, name='agregar_comentario'),
     path('verificar_primer_ves/', views.verificar_primer_ves, name='verificar_primer_ves'),
    path('Buscar_recetas_login',views.Buscar_recetas_login,name='Buscar_recetas_login'),

    path('favorito_receta',views.favorito_receta,name='favorito_receta'),

    path('plan-comida/crear/', views.crear_plan_comida, name='crear_plan_comida'),
    path('plan-comida/eliminar/<int:id>/', views.eliminar_plan_comida, name='eliminar_plan_comida'),

]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
