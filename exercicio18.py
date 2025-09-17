class Fila:
    def __init__(self):
        self._items = []

    def enqueue(self, item):
        self._items.append(item)

    def dequeue(self):
        if not self.is_Empty():
            return self._items.pop(0)
        return None

    def is_Empty(self):
        return len(self._items) == 0

fila_exemplo = Fila()
fila_exemplo.enqueue("A")
fila_exemplo.enqueue("B")
fila_exemplo.enqueue("C")

print(f"\nNova Fila está vazia? {fila_exemplo.is_Empty()}")
print(f"Dequeue: {fila_exemplo.dequeue()}")
print(f"Dequeue: {fila_exemplo.dequeue()}")
fila_exemplo.enqueue("D")
print(f"Dequeue: {fila_exemplo.dequeue()}")
print(f"Dequeue: {fila_exemplo.dequeue()}")
print(f"Fila está vazia? {fila_exemplo.is_Empty()}")