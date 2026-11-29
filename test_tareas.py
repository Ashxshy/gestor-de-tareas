from tareas import agregar_tarea

def test_agregar_tarea():
    lista = []
    agregar_tarea(lista, "Estudiar", "2026-11-30")
    assert len(lista) == 1
    assert lista[0]["titulo"] == "Estudiar"
    assert lista[0]["fecha"] == "2026-11-30"
    assert lista[0]["completada"] == False