import json
import os

from tareas import agregar_tarea, completar_tarea, eliminar_tarea

ARCHIVO = "tareas.json"


def cargar_tareas():
    if os.path.exists(ARCHIVO):
        try:
            with open(ARCHIVO, "r", encoding="utf-8") as f:
                return json.load(f)
        except json.JSONDecodeError:
            return []
    return []


def guardar_tareas(lista):
    with open(ARCHIVO, "w", encoding="utf-8") as f:
        json.dump(lista, f, ensure_ascii=False, indent=2)


def mostrar_tareas(lista):
    if not lista:
        print("No hay tareas.")
        return
    for tarea in lista:
        estado = "Completada" if tarea["completada"] else "Pendiente"
        print(f"{tarea['id']}. {tarea['titulo']} - {tarea['fecha']} - {estado}")


def pedir_id():
    try:
        return int(input("ID de la tarea: "))
    except ValueError:
        print("Debes escribir un número.")
        return None


def main():
    lista = cargar_tareas()
    while True:
        print("\n1. Agregar tarea")
        print("2. Ver tareas")
        print("3. Marcar como completada")
        print("4. Eliminar tarea")
        print("5. Salir")
        opcion = input("Elige una opción: ")

        if opcion == "1":
            titulo = input("Título: ")
            fecha = input("Fecha de entrega (AAAA-MM-DD): ")
            try:
                agregar_tarea(lista, titulo, fecha)
                guardar_tareas(lista)
                print("Tarea agregada.")
            except ValueError as error:
                print(error)
        elif opcion == "2":
            mostrar_tareas(lista)
        elif opcion == "3":
            mostrar_tareas(lista)
            id_tarea = pedir_id()
            if id_tarea is not None:
                if completar_tarea(lista, id_tarea):
                    guardar_tareas(lista)
                    print("Tarea completada.")
                else:
                    print("No existe una tarea con ese ID.")
        elif opcion == "4":
            mostrar_tareas(lista)
            id_tarea = pedir_id()
            if id_tarea is not None:
                if eliminar_tarea(lista, id_tarea):
                    guardar_tareas(lista)
                    print("Tarea eliminada.")
                else:
                    print("No existe una tarea con ese ID.")
        elif opcion == "5":
            print("Hasta luego.")
            break
        else:
            print("Opción no válida.")


if __name__ == "__main__":
    main()