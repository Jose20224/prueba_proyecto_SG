import os
import requests

API_KEY = os.getenv("SPOONACULAR_API_KEY")
BASE_URL = "https://api.spoonacular.com/recipes/complexSearch"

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
