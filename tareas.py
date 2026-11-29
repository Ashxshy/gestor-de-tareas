# {titulo":Estudiar", "fecha":2026-11-30","completada":False}
# # Las tareas se guardan en una lista.

def agregar_tarea(lista, titulo, fecha):
    """Agrega una tarea nueva a la lista, marcada como no completada."""
    tarea = {
        "titulo": titulo,
        "fecha": fecha,
        "completada": False,
    }
    lista.append(tarea)
    return tarea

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
