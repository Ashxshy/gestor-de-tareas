# Cada tarea es un diccionario:
# {"titulo": "Estudiar", "fecha": "2026-11-30", "completada": False}
# Las tareas se guardan en una lista.

def agregar_tarea(lista, titulo, fecha):
 """Crea una tarea nueva y la agrega a la lista."""
 tarea = {"titulo": titulo, "fecha": fecha, "completada": False}
 lista.append(tarea)
 return tarea