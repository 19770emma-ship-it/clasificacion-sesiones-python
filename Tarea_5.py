# codigo fuente problema de estructura repetitiva: 1
# programa para clasificar entre alto, medio y bajo por clientes ID por tiempo de sesion y clics dentro de esta
# Nombre: Emmanuel Llanos Narváez
# Grupo: 640
# Programa: Ingeniería en Inteligencia Artificial y Ciencia de Datos
# Código fuente: autoría propia

# Cada fila = [ID del cliente, segundos, clics]
sesiones = [
    [101, 180, 9],
    [102, 181, 9],
    [103, 181, 8],
    [104, 60, 5],
    [105, 59, 5],
    [106, 100, 3],
    [107, 100, 2],
    [108, 201, 2],
]

SEGUNDOS_ALTO = 180  #Mas de 180 segundos para clasificar como alto
CLICS_ALTO = 8       #Mas de 8 clics para clasificar como alto
SEGUNDOS_BAJO = 60   #Menos de 60 segundos para clasificar como bajo
CLICS_BAJO = 3       #Menos de 3 clics para clasificar como bajo

def clasificar_compromiso(segundos_sesion, clics):
    """Clasifica un usuario según su sesion y sus clics."""

    # Alto: debe cumplir AMBAS condiciones a la vez
    if segundos_sesion > SEGUNDOS_ALTO and clics > CLICS_ALTO:
        return "Alto"

    # Bajo: basta con que se cumpla UNA de las dos
    elif segundos_sesion < SEGUNDOS_BAJO or clics < CLICS_BAJO:
        return "Bajo"

    # Medio: todo lo que no fue Alto ni Bajo
    else:
        return "Medio"

for fila in sesiones:
    id_cliente = fila[0]
    segundos_sesion = fila[1]
    clics = fila[2]

    # Llamamos a la función para clasificar a la sesion del cliente
    clasificacion = clasificar_compromiso(segundos_sesion, clics)

    print(f"Cliente {id_cliente}: Clasificación = {clasificacion}")
