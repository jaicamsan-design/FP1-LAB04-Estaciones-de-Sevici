from collections import namedtuple
from math import sqrt

EstacionSevici = namedtuple("EstacionSevici", 
    "nombre, direccion, latitud, longitud, capacidad, puestos_libres, bicicletas_disponibles")

def selecciona_color(estacion:EstacionSevici) -> str:
    """
    Devuelve el color en que debe pintarse cada estación según su disponibilidad.

    Parámetros:
    estacion: EstacionSevici

    Devuelve:
    str: "green", "orange", "red" o "gray"
    """
    if estacion.capacidad <= 0 or estacion.bicicletas_disponibles <= 0:
        return "gray"
    
    disponibilidad = estacion.bicicletas_disponibles / estacion.capacidad

    if disponibilidad >= 2/3:
        return "green"
    if disponibilidad >= 1/3:
        return "orange"
    if 0 < disponibilidad < 1/3:
        return "red"

def calcula_estadisticas(estaciones: list[EstacionSevici]) -> tuple[int, int, float, int]:
    """
    Calcula estadísticas de las estaciones.
    Parametros:
    estaciones: lista de EstacionSevici
    Devuelve:
    tupla con (total de bicicletas libres, total de capacidad, porcentaje de ocupación, total de estaciones)
    """
    bicicletas_libres = 0
    capacidad_total = 0
    num_estaciones = 0    
    
    for estacion in estaciones:
        num_estaciones += 1

        bicicletas_libres += estacion.bicicletas_disponibles

        capacidad_total += estacion.capacidad

    porcentaje_ocupacion = (estacion.bicicletas_disponibles * 100) / estacion.capacidad

    return (bicicletas_libres, capacidad_total, porcentaje_ocupacion, num_estaciones)

def busca_estaciones_direccion(estaciones: list[EstacionSevici], direccion_parcial: str) -> list[EstacionSevici]:
    """
    Busca las estaciones que contengan en su dirección (subcadena, sin distinguir mayúsculas/minúsculas) la dirección parcial dada.    

    Parametros:
    estaciones: lista de EstacionSevici
    direccion_parcial: subcadena a buscar en la dirección de las estaciones

    Devuelve:
    lista de EstacionSevici que cumplen el criterio
    """
    resultado = []

    for estacion in estaciones:
        if direccion_parcial.lower() in estacion.direccion.lower():
            resultado.append(estacion)

    return resultado

def busca_estaciones_con_disponibilidad(estaciones:list[EstacionSevici], min_disponibilidad: float = 0.5) -> list[EstacionSevici]:
    """
    Devuelve una lista de EstacionSevici con al menos el porcentaje mínimo de bicicletas disponible
    indicado.

    Parametros:
    estaciones: lista de EstacionSevici
    min_disponibilidad: porcentaje mínimo de bicicletas disponibles (0.0 a 1.0)
    
    Devuelve:
    lista de EstacionSevici
    """
    resultado = []

    for estacion in estaciones:
        if estacion.bicicletas_disponibles != 0 and (estacion.bicicletas_disponibles / estacion.capacidad) >= min_disponibilidad:
            resultado.append(estacion)

    return resultado

def calcula_distancia(p1: tuple[float, float], p2: tuple[float, float]) -> float:
    """
    Calcula la distancia euclídea entre dos puntos (latitud, longitud).

    Parámetros:
    p1: tupla (latitud, longitud) del primer punto
    p2: tupla (latitud, longitud) del segundo punto

    Devuelve:
    float: distancia euclídea entre los dos puntos
    """
    distancia = sqrt((p2[0] - p1[0])**2 + (p2[1] - p1[1])**2)
    return distancia

def busca_estacion_mas_cercana(estaciones:list[EstacionSevici], punto:tuple[float, float]) -> EstacionSevici | None:
    """
    Devuelve la estación más cercana al punto dado (latitud, longitud) que tenga al menos una bicicleta disponible.
    
    Parametros:
    estaciones: lista de EstacionSevici
    punto: tupla (latitud, longitud)

    Devuelve:
    EstacionSevici más cercana con al menos una bicicleta disponible, o None si no hay ninguna.
    """ 
    estacion_mas_cercana = None
    
    for estacion in estaciones:
        if estacion.bicicletas_disponibles > 0:
            if estacion_mas_cercana == None:
                estacion_mas_cercana = estacion

            else:
                e = (estacion.latitud, estacion.longitud)
                if calcula_distancia(punto, e) < calcula_distancia(punto, (estacion_mas_cercana.latitud, estacion_mas_cercana.longitud)):
                    estacion_mas_cercana = estacion

    return estacion_mas_cercana

def calcula_ruta(estaciones:list[EstacionSevici], origen:tuple[float, float], destino:tuple[float, float]) -> tuple[EstacionSevici | None, EstacionSevici | None]   :
    """
    Devuelve las estaciones más cercanas al punto de origen y destino dados, que tengan al menos una bicicleta disponible.

    Parametros: 
    estaciones: lista de EstacionSevici
    origen: tupla (latitud, longitud) del punto de origen
    destino: tupla (latitud, longitud) del punto de destino

    Devuelve:
    tupla con (estacion_origen, estacion_destino)
    """
    estacion_origen = busca_estacion_mas_cercana(estaciones, origen)

    estacion_destino = busca_estacion_mas_cercana(estaciones, destino)

    return (estacion_origen, estacion_destino)

