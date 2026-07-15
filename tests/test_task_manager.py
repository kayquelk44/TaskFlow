from src.task_manager import TaskManager


def test_adicionar_tarefa():
    manager = TaskManager()

    manager.adicionar_tarefa(
        "Estudar",
        "Revisar Engenharia de Software",
        "Alta"
    )

    assert len(manager.tarefas) == 1
    assert manager.tarefas[0]["titulo"] == "Estudar"


def test_remover_tarefa():
    manager = TaskManager()

    manager.adicionar_tarefa(
        "Teste",
        "Descrição",
        "Baixa"
    )

    manager.remover_tarefa(0)

    assert len(manager.tarefas) == 0