# Cada tarea es un diccionario:
# {"titulo": "Estudiar", "fecha": "2026-11-30", "completada": False}
# Las tareas se guardan en una lista.

def agregar_tarea(lista, titulo, fecha):
    tarea = {"titulo": titulo, "fecha": fecha, "completada": False}
    lista.append(tarea)

def completar_tarea(lista, posicion):
    if posicion < 0 or posicion >= len(lista):
        return False
    lista[posicion]["completada"] = True
    return True

def eliminar_tarea(lista, posicion):
    if posicion < 0 or posicion >= len(lista):
        return False
    lista.pop(posicion)
    return True