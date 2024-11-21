import os
import requests
import re


API_KEY = os.getenv("SPOONACULAR_API_KEY")
BASE_URL = "https://api.spoonacular.com/recipes/complexSearch"

BASE_URL_Ramndo = "https://api.spoonacular.com/recipes/random"

Base_url_ID ="https://api.spoonacular.com/recipes/informationBulk"

def limpiar_html(texto):
    if texto == "No disponible":
        return texto
    else:
        # Eliminar las etiquetas <a> y </a> y su contenido
        texto_sin_a = re.sub(r'<a.*?>.*?</a>', '', texto)
        
        # Eliminar las etiquetas <b> y </b> pero mantener el contenido
        texto_sin_b = re.sub(r'<b>|</b>', '', texto_sin_a)
        
        # Buscar la posición del último '%'
        posicion_ultimo_porcentaje = texto_sin_b.rfind('%')
        
        if posicion_ultimo_porcentaje != -1:
            # Cortar el texto hasta el último '%'
            texto_sin_b = texto_sin_b[:posicion_ultimo_porcentaje + 1]
        
        # Eliminar todas las etiquetas HTML restantes
        texto_final = re.sub(r'<[^>]+>', '', texto_sin_b)

      
        puntos = texto_final.split(".")
        
        # Si hay al menos 3 puntos, devolvemos el texto hasta el tercer punto
        if len(puntos) >= 3:
            return ".".join(puntos[:3]) + "."
        else:
            # Si no hay 3 puntos, devolvemos el texto tal cual está
            return texto_final

    
def buscar_recetas(consulta, diet=None, intolerances=None):
    params = {
        "query": consulta,
        "apiKey": API_KEY,
        "number": 10,  # Número de recetas a obtener
        "diet": diet,
        "intolerances": intolerances,
    }
    response = requests.get(BASE_URL, params=params)
    if response.status_code == 200:
        return response.json()  # Devuelve la respuesta en formato JSON
    else:
        return {"error": "No se pudieron obtener las recetas"}


def obtener_recetas_random():
    params = {
        "apiKey": API_KEY,
        "number": 9,  # Número máximo de recetas aleatorias
        'diet': 'vegetarian'
    }
    response = requests.get(BASE_URL_Ramndo, params=params)

    if response.status_code == 200:
        recetas = response.json().get("recipes", [])
       
        # Procesa y devuelve solo los datos deseados: id, nombre, imagen, cuisine, types of meal
        recetas_procesadas = [
            {
                "id": receta["id"],
                "nombre": receta["title"],
                "imagen": receta.get("image", "{% static 'saborG/ICON/3.png' %}"),  # Imagen predeterminada si no hay imagen
                "summary": limpiar_html(receta.get("summary", "No disponible")),
            }
            for receta in recetas
        ]
        
        return recetas_procesadas
    else:
        return {"error": "No se pudieron obtener las recetas"}





def obtener_receta_por_id(id_receta):
    
    params = {
        "apiKey": API_KEY,
        "ids":id_receta,
    }

    response = requests.get(Base_url_ID, params=params)
    
    if response.status_code == 200:
        receta = response.json()
        
        return receta
    else:
        print(f"Error: {response.status_code} - {response.json().get('message', 'Ocurrió un error')}")
        return None


def obtener_recetas_filtradas_comida(categorias):
    """
    Consulta la API para obtener recetas filtradas por categorías.
    """
    params = {
        "apiKey": API_KEY,
        "number": 9,  # Número máximo de recetas
        "type": ",".join(categorias),  # Convierte las categorías en una lista separada por comas
    }
    response = requests.get(BASE_URL_Ramndo, params=params)

    if response.status_code == 200:
        recetas = response.json().get("recipes", [])
       
        # Procesa y devuelve solo los datos deseados: id, nombre, imagen, descripción
        recetas_procesadas = [
            {
                "id": receta["id"],
                "nombre": receta["title"],
                "imagen": receta.get("image", "{% static 'saborG/ICON/3.png' %}"),  # Imagen predeterminada
                "summary": limpiar_html(receta.get("summary", "No disponible")),
            }
            for receta in recetas
        ]
        return recetas_procesadas
    else:
        return {"error": "No se pudieron obtener las recetas"}


def obtener_recetas_filtradas_por_dieta(dietas):
    """
    Consulta la API para obtener recetas filtradas por dietas.
    """
    params = {
        "apiKey": API_KEY,
        "number": 9,  # Número máximo de recetas
        "diet": ",".join(dietas),  # Convierte las dietas en una lista separada por comas
    }
    response = requests.get(BASE_URL_Ramndo, params=params)

    if response.status_code == 200:
        recetas = response.json().get("recipes", [])
       
        # Procesa y devuelve solo los datos deseados: id, nombre, imagen, descripción
        recetas_procesadas = [
            {
                "id": receta["id"],
                "nombre": receta["title"],
                "imagen": receta.get("image", "{% static 'saborG/ICON/3.png' %}"),  # Imagen predeterminada
                "summary": limpiar_html(receta.get("summary", "No disponible")),
            }
            for receta in recetas
        ]
        return recetas_procesadas
    else:
        return {"error": "No se pudieron obtener las recetas"}



def obtener_recetas_filtradas_por_usuario(dietas, intolerancias):
    """
    Consulta la API para obtener recetas filtradas por dietas e intolerancias.
    Si no se proporcionan filtros, devuelve recetas aleatorias.
    """
    params = {
        "apiKey": API_KEY,
        "number": 9,  # Número máximo de recetas
    }

    # Añadir filtros de dietas
    if dietas:
        params["diet"] = ",".join(dietas)

    # Añadir filtros de intolerancias
    if intolerancias:
        params["intolerances"] = ",".join(intolerancias)

    # Realizar la petición
    response = requests.get(BASE_URL, params=params)

    if response.status_code == 200:
        recetas = response.json().get("results", [])

        # Procesar y devolver solo los datos deseados: id, nombre, imagen, descripción
        recetas_procesadas = [
            {
                "id": receta["id"],
                "nombre": receta["title"],
                "imagen": receta.get("image", "{% static 'saborG/ICON/3.png' %}"),  # Imagen predeterminada
                "summary": limpiar_html(receta.get("summary", "No disponible")),
            }
            for receta in recetas
        ]
        return recetas_procesadas
    else:
        return {"error": "No se pudieron obtener las recetas"}
