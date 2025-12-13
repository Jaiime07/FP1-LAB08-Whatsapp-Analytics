from collections import namedtuple, Counter, defaultdict
from datetime import date

# Nombres de los días de la semana
DIAS_SEMANA = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo"]

Mensaje = namedtuple('Mensaje', ['fecha', 'hora', 'usuario', 'texto'])

def calcula_rango_fechas(mensajes: list[Mensaje])-> tuple[date, date] | None:
    """
    Devuelve el rango de fechas de los mensajes recibidos.

    Parametros:
    mensajes (list[Mensaje]): Lista de mensajes (ordenados cronológicamente).

    Devuelve:
    tuple[date, date] | None: Tupla con la fecha del primer y último mensaje, o None si la lista está vacía.
    """
    if not mensajes:
        return None
    return mensajes[0].fecha, mensajes[-1].fecha

def filtra_mensajes_por_fechas(mensajes: list[Mensaje], fecha_inicio: date|None=None, fecha_fin: date|None=None) -> list[Mensaje]:
    """
    Filtra los mensajes comprendidos entre dos fechas (inclusive). Si
    alguna de las fechas es None, no se aplica ese límite.

    Parámetros:
    mensajes (list[Mensaje]): Lista de mensajes.
    fecha_inicio (date|None): Fecha de inicio (inclusive) o None.
    fecha_fin (date|None): Fecha de fin (inclusive) o None.

    Devuelve:
    list[Mensaje]: Lista de mensajes filtrados.
    """
    #msj_entre_fechas = []
    #for mensaje in mensajes:
    #    if (fecha_inicio == None or fecha_inicio <= mensaje.fecha) and (fecha_fin == None or fecha_fin >= mensaje.fecha):
    #        msj_entre_fechas.append(mensaje)
    #return msj_entre_fechas

    return [mensaje for mensaje in mensajes if 
            (fecha_inicio == None or fecha_inicio <= mensaje.fecha) 
            and (fecha_fin == None or fecha_fin >= mensaje.fecha)]

def cuenta_mensajes_por_usuario(mensajes: list[Mensaje]) -> dict[str, int]:
    """
    Devuelve un diccionario con el número de mensajes por usuario.

    Parámetros:
    mensajes (list[Mensaje]): Lista de mensajes.

    Devuelve:
    dict[str, int]: Diccionario con el conteo de mensajes por usuario.
    """
    #lista_usuario = [] 
    #for mensaje in mensajes:
    #    lista_usuario.append(mensaje.usuario)
    
    lista_usuario = [mensaje.usuario for mensaje in mensajes] 
    return Counter(lista_usuario)

def cuenta_mensajes_por_hora(mensajes: list[Mensaje]) -> dict[int, int]:
    """
    Devuelve un diccionario con el número de mensajes por hora del día (0-23).

    Parámetros:
    mensajes (list[Mensaje]): Lista de mensajes.

    Devuelve:
    dict[int, int]: Diccionario con el conteo de mensajes por hora.
    """  
    lista_horas = []  
    for mensaje in mensajes:
        hora = mensaje.hora #el campo 'hora' es de tipo time, por lo que es una tupla (hour, second)
        lista_horas.append(hora.hour)
    return Counter(lista_horas)
    
def cuenta_mensajes_por_dia_semana(mensajes: list[Mensaje]) -> dict[str, int]:
    """
    Devuelve un diccionario con el número de mensajes por día de la semana.
    Las claves deben ser los nombres de los días: Lunes, Martes...

    Parámetros:
    mensajes (list[Mensaje]): Lista de mensajes.

    Devuelve:
    dict[str, int]: Diccionario con el conteo de mensajes por día de la semana.
    """
    lista_dias = []
    for mensaje in mensajes:  #DIAS_SEMANA[0] será lunes, por lo que accediendo al weekday() de cada mensaje obtenemos 
        lista_dias.append(DIAS_SEMANA[mensaje.fecha.weekday()])   # el día de cada mensaje
    return Counter(lista_dias)
      
def calcula_longitud_media_por_usuario(mensajes: list[Mensaje]) -> dict[str, float]:
    """
    Devuelve un diccionario con la longitud media de los mensajes por usuario.

    Parámetros: 
    mensajes (list[Mensaje]): Lista de mensajes.

    Devuelve:
    dict[str, float]: Diccionario con la longitud media de los mensajes por usuario.
    """
    mensajes_usuario = cuenta_mensajes_por_usuario(mensajes)
    longitudes_por_usuario = defaultdict(list)
    media_por_usuario = defaultdict(float)
    usuarios = set(mensaje.usuario for mensaje in mensajes)

    for mensaje in mensajes:
        longitudes_por_usuario[mensaje.usuario].append(len(mensaje.texto))

    for usuario, longitudes in longitudes_por_usuario.items():
        media_por_usuario[usuario] = sum(longitudes) / mensajes_usuario[usuario]
    return media_por_usuario


def detecta_dia_mas_activo(mensajes: list[Mensaje]) -> tuple[date, int]|None:
    """Devuelve una tupla (fecha, numero_mensajes) del día con más actividad.

    Parámetros:
    mensajes (list[Mensaje]): Lista de mensajes.

    Devuelve:
    tuple[date, int]|None: Tupla con la fecha y el número de mensajes, o None si no hay mensajes.
    """
    if not mensajes:
        return
    lista_fechas = []
    for mensaje in mensajes:
        lista_fechas.append(mensaje.fecha)
    return Counter(lista_fechas).most_common(1)[0]
    

def analiza_palabras_caracteristicas(mensajes: list[Mensaje], usuario: str, n: int = 100) -> list[tuple[str, int]]:
    """
    Devuelve un diccionario con las n palabras más características de un usuario y sus recuentos. 
    Los recuentos se calculan sumando las apariciones de las palabras en mensajes del usuario y restando las 
    apariciones de esas palabras en mensajes de otros usuarios.

    Parámetros:
    mensajes (list[Mensaje]): Lista de mensajes.
    usuario (str): Nombre del usuario a analizar.
    n (int): Número de palabras más frecuentes a devolver.

    Devuelve:
    list[tuple[str, int]]: Lista con las n palabras más frecuentes y su conteo.
    """
    contador = Counter()
    for mensaje in mensajes:
        palabras = mensaje.texto.lower().split()
        for palabra in palabras:
            if not palabra.isalpha():
                palabras.remove(palabra)
        if mensaje.usuario == usuario:
            contador.update(palabras)
        elif mensaje.usuario != usuario:
            contador.subtract(palabras)
    return contador.most_common(n)