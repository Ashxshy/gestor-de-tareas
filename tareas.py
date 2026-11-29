# {titulo":Estudiar", "fecha":2026-11-30","completada":False}
# # Las tareas se guardan en una lista.

def agregar_tarea(lista, titulo, fecha):
    lista.append({
        "titulo": titulo,
        "fecha": fecha,
        "completada": False
    })

    