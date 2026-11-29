from tareas import agregar_tarea, completar_tarea, eliminar_tarea

def mostrar_tareas(lista):
    if not lista:
        print("No hay tareas.")
        return
    for i, tarea in enumerate(lista):
        estado = "Completada" if tarea["completada"] else "Pendiente"
        print(f"{i + 1}. {tarea['titulo']} - {tarea['fecha']} - {estado}")

def main():
    lista = []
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
            agregar_tarea(lista, titulo, fecha)
            print("Tarea agregada.")
        elif opcion == "2":
            mostrar_tareas(lista)
        elif opcion == "3":
            mostrar_tareas(lista)
            numero = int(input("Número de la tarea: "))
            if completar_tarea(lista, numero - 1):
                print("Tarea completada.")
            else:
                print("Número no válido.")
        elif opcion == "4":
            mostrar_tareas(lista)
            numero = int(input("Número de la tarea: "))
            if eliminar_tarea(lista, numero - 1):
                print("Tarea eliminada.")
            else:
                print("Número no válido.")
        elif opcion == "5":
            print("Hasta luego.")
            break
        else:
            print("Opción no válida.")

if __name__ == "__main__":
    main()