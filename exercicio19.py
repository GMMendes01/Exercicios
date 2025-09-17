class SistemaAtendimento:
    def __init__(self):
        self.fila_prioritaria = []
        self.fila_normal = []

    def enqueue(self, cliente, prioridade=False):
        if prioridade:
            self.fila_prioritaria.append(cliente)
        else:
            self.fila_normal.append(cliente)

    def dequeue(self):
        if self.fila_prioritaria:
            return self.fila_prioritaria.pop(0)
        elif self.fila_normal:
            return self.fila_normal.pop(0)
        return "Nenhuma fila tem clientes para atendimento."

    def status(self):
        return f"Prioritária: {len(self.fila_prioritaria)} | Normal: {len(self.fila_normal)}"

sistema = SistemaAtendimento()
sistema.enqueue("Cliente_1", prioridade=False)
sistema.enqueue("Cliente_A", prioridade=True)
sistema.enqueue("Cliente_2", prioridade=False)
sistema.enqueue("Cliente_B", prioridade=True)

print(f"Status Inicial: {sistema.status()}")

print(f"Atendendo: {sistema.dequeue()}")
print(f"Atendendo: {sistema.dequeue()}")
print(f"Status após 2 atendimentos: {sistema.status()}")

sistema.enqueue("Cliente_C", prioridade=True)

print(f"Atendendo: {sistema.dequeue()}")
print(f"Atendendo: {sistema.dequeue()}")
print(f"Atendendo: {sistema.dequeue()}")
print(f"Atendendo: {sistema.dequeue()}")