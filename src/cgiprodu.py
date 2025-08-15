# Diccionario "super completo" para una productora CGI mejorado
cgi_producciones = {
    "nombre": "VFX Studio",
    "fundacion": 2010,
    "activo": True,
    "ubicacion": {
        "pais": "Argentina",
        "ciudad": "Buenos Aires",
        "direccion": "Calle Falsa 123",
        "oficinas_secundarias": ["Córdoba", "Rosario"]
    },
    "proyectos": [
        {"titulo": "Animacion Robotica", "año": 2022, "tipo": "Animación 3D", "duracion_min": 15},
        {"titulo": "Efectos Especiales Pelicula X", "año": 2023, "tipo": "VFX", "duracion_min": 120},
        {"titulo": "Video Musical Y", "año": 2021, "tipo": "Compositing", "duracion_min": 5}
    ],
    "equipo": [
        {"nombre": "Mauro", "rol": "Director de CGI", "edad": 30, "habilidades": ["Maya", "Blender"]},
        {"nombre": "Ana", "rol": "Modeladora 3D", "edad": 28, "habilidades": ["ZBrush", "Substance Painter"]},
        {"nombre": "Lucas", "rol": "Animador", "edad": 25, "habilidades": ["Houdini", "After Effects"]}
    ],
    "clientes": ["Warner Bros", "Disney", "Netflix", "Amazon Studios"],
    "tecnologias": ("Maya", "Blender", "Houdini", "Unreal Engine", "Substance Painter", "After Effects"),
    "premios": {
        "mejor_vfx": 2022,
        "mejor_animacion": 2021,
        "mejor_corto": 2023
    },
    "colaboraciones": {
        "internacionales": ["USA", "España", "Japón"],
        "locales": ["Argentina", "Chile"],
        "freelancers": [{"nombre": "Diego", "pais": "México"}, {"nombre": "Lucia", "pais": "Colombia"}]
    },
    "presupuesto_anual": 2500000.50,
    "contacto": {
        "email": "info@vfxstudio.com",
        "telefono": "+54 11 1234-5678",
        "redes": {
            "instagram": "@vfxstudio",
            "linkedin": "VFX Studio",
            "youtube": "VFX Studio Channel"
        }
    },
    "proyectos_activos": {"animacion_robotica", "pelicula_x"},
    "comentarios": None,
    "ubicaciones_produccion": [
        {"pais": "Argentina", "ciudades": ["Buenos Aires", "Rosario"]},
        {"pais": "España", "ciudades": ["Madrid", "Barcelona"]}
    ],
    "recursos": {
        "hardware": ["PC Gamer", "Mac Pro", "Server Render Farm"],
        "software": ["Maya", "Blender", "Houdini", "Unreal Engine"]
    }
}

# Mostrar el diccionario de forma legible
from pprint import pprint
pprint(cgi_producciones, width=120)
