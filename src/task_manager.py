class TaskManager:

    def __init__(self):
        self.tarefas = []

    def adicionar_tarefa(self, titulo, descricao, prioridade):

        self.tarefas.append({
            "titulo": titulo,
            "descricao": descricao,
            "prioridade": prioridade
        })

    def remover_tarefa(self, indice):

        if 0 <= indice < len(self.tarefas):
            self.tarefas.pop(indice)