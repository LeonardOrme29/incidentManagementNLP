from dotenv import load_dotenv
import os
from openai import OpenAI

load_dotenv(dotenv_path='./enviomment.env')
api_key = os.getenv("API_KEY")
cant = os.getenv("CANT")
category = os.getenv("CATEGORY")
ncategory = os.getenv("NCATEGORY")
data = os.getenv("DATA")

client = OpenAI(api_key=api_key)  
client.base_url = "https://api.deepseek.com/v1"

response = client.chat.completions.create(
    model="deepseek-reasoner",
    messages=[
        {
            "role": "user",
            "content": (
                "Eres un cliente que reporta un incidente en un servicio de gestión de incidencias tecnológicas en el rubro farmacéutico.  "
                f"Te voy a dar algunos ejemplos de incidencias de la categoría Mesa de Ayuda {category}. "
                "Sigue las siguientes instrucciones: "
                "Las incidencias deben estar limitadas a un máximo de 256 y un mínimo de 10 palabras. "
                "Parafrasea, emplea sinónimos u homónimos. "
                "Sé lo más natural posible. "
                "Debes hablar en español. "
                "El usuario que escribe las incidencias no tiene conocimiento técnico amplio."
                "Puedes usar como referencias los siguientes ejemplos de incidencia de esta categoría. "
                f"La data esta separada por punto y coma > {data}"
                f"Basándose en el estilo y contenido de esas incidencias, crea {cant} registros. "
                "Para la salida, quiero que me des lo generado en formato csv, separado por comas "
                "y genera una id autoincremental. En la descripcion del incidente, colocalo entre comillas"
                f"Ejemplo: "
                f"id,description,{category}"
                f"01, ’Buenos días su apoyo con el…’, {category}"
            )
        }
    ]
)

# Forma correcta de acceder al contenido:
texto = response.choices[0].message.content

# Guardar en archivo TXT
with open(f"results/{ncategory}.txt", "w", encoding="utf-8") as f:
    f.write(texto)

# Guardar en archivo TXT
with open(f"results/{ncategory}.csv", "w", encoding="utf-8") as f:
    f.write(texto)

print(f"Archivo guardado como {ncategory}.csv")


