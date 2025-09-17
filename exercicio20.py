class FilaCircular:
    def __init__(self, capacity):
        self.capacity = capacity
        self.queue = [None] * capacity
        self.head = 0
        self.tail = 0
        self.size = 0

    def enqueue(self, item):
        self.queue[self.tail] = item
        self.tail = (self.tail + 1) % self.capacity
        
        if self.size < self.capacity:
            self.size += 1
        else:
            self.head = self.tail 

    def dequeue(self):
        if self.is_Empty():
            return None
        
        item = self.queue[self.head]
        self.queue[self.head] = None
        self.head = (self.head + 1) % self.capacity
        self.size -= 1
        return item

    def is_Empty(self):
        return self.size == 0

fila_c = FilaCircular(capacity=3)
fila_c.enqueue(10)
fila_c.enqueue(20)
fila_c.enqueue(30)
print(f"\nFila após 3 ENQUEUEs (capacidade 3): {fila_c.queue}")

fila_c.enqueue(40) # Sobrescreve o 10
print(f"Fila após 40 (sobrescrito): {fila_c.queue}")

print(f"Dequeue: {fila_c.dequeue()}")
print(f"Dequeue: {fila_c.dequeue()}")

fila_c.enqueue(50)
print(f"Fila após 50: {fila_c.queue}")
print(f"Dequeue: {fila_c.dequeue()}")
print(f"Fila final: {fila_c.queue}")