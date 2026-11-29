# Tarea: {"id": 1, "titulo": "Estudiar",
# "fecha": "2026-11-30", "completada": False}

def _buscar_posicion(lista, id_tarea):
    """Devuelve la posición de la tarea con ese id o None si no existe."""
    for i, tarea in enumerate(lista):
        if tarea["id"] == id_tarea:
            return i
    return None


def agregar_tarea(lista, titulo, fecha):
    """Agrega una tarea nueva marcada como no completada."""
    if not titulo.strip():
        raise ValueError("El título no puede estar vacío")
    nuevo_id = max((t["id"] for t in lista), default=0) + 1
    tarea = {"id": nuevo_id, "titulo": titulo, "fecha": fecha, "completada": False}
    lista.append(tarea)
    return tarea


def completar_tarea(lista, id_tarea):
    """Marca una tarea como completada. Devuelve False si no existe."""
    pos = _buscar_posicion(lista, id_tarea)
    if pos is None:
        return False
    lista[pos]["completada"] = True
    return True


def eliminar_tarea(lista, id_tarea):
    """Elimina una tarea. Devuelve False si no existe."""
    pos = _buscar_posicion(lista, id_tarea)
    if pos is None:
        return False
    lista.pop(pos)
    return True