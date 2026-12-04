# Clasificación de compromiso de sesiones de clientes

Programa en Python que evalúa el nivel de compromiso de cada sesión de un cliente en una plataforma digital, clasificándola como **Alto**, **Medio** o **Bajo** según su duración y su número de clics.

Solución del Problema 1 del Anexo 4 (Banco de problemas) de la Fase 5 – Evaluación Final POA, curso Fundamentos de Programación, UNAD.

## Datos de entrada

La matriz `sesiones` tiene una fila por sesión, con este formato:

`[ID del cliente, duración de la sesión (en segundos), número de clics]`

El programa trae 8 sesiones de ejemplo, que incluyen los valores límite de cada regla.

## Reglas de clasificación

| Clasificación | Condición |
|---|---|
| Alto | Más de 180 segundos **y** más de 8 clics (deben cumplirse las dos) |
| Bajo | Menos de 60 segundos **o** menos de 3 clics (basta con una) |
| Medio | Cualquier otro caso |

## Cómo está organizado el código

- **Constantes:** los límites de las reglas (180, 8, 60 y 3) están definidos al inicio con nombre propio.
- **Función `clasificar_compromiso(segundos_sesion, clics)`:** aplica las reglas con `if / elif / else` y devuelve "Alto", "Bajo" o "Medio".
- **Ciclo `for`:** recorre la matriz fila por fila, llama a la función con los segundos y los clics, y muestra el ID del cliente con su clasificación.

## Cómo ejecutarlo

Requiere tener Python 3 instalado. Desde la carpeta del archivo:

```
python3 Tarea_5.py
```

## Ejemplo de salida

```
Cliente 101: Clasificación = Medio
Cliente 102: Clasificación = Alto
Cliente 103: Clasificación = Medio
Cliente 104: Clasificación = Medio
Cliente 105: Clasificación = Bajo
Cliente 106: Clasificación = Medio
Cliente 107: Clasificación = Bajo
Cliente 108: Clasificación = Bajo
```

## Autor

Emmanuel Llanos Narvaez
Fundamentos de Programación – UNAD CEAD Cali – Grupo 640
