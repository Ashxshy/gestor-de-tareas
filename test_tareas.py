from tareas import agregar_tarea, completar_tarea, eliminar_tarea

def test_agregar_tarea():
    lista = []
    agregar_tarea(lista, "Estudiar", "2026-11-30")
    assert len(lista) == 1
    assert lista[0]["titulo"] == "Estudiar"
    assert lista[0]["fecha"] == "2026-11-30"
    assert lista[0]["completada"] == False

def test_completar_tarea():
    lista = []
    tarea = agregar_tarea(lista, "Estudiar", "2026-11-30")
    assert completar_tarea(lista, tarea["id"]) == True
    assert lista[0]["completada"] == True

def test_eliminar_tarea():
    lista = []
    tarea = agregar_tarea(lista, "Estudiar", "2026-11-30")
    assert eliminar_tarea(lista, tarea["id"]) == True
    assert len(lista) == 0

def test_id_inexistente():
    lista = []
    assert completar_tarea(lista, 5) == False
    assert eliminar_tarea(lista, 5) == False
    