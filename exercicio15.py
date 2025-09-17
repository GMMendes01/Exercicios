class Pilha:
    def __init__(self):
        self._items = []

    def push(self, item):
        self._items.append(item)

    def pop(self):
        if not self.is_Empty():
            return self._items.pop()
        return None

    def is_Empty(self):
        return len(self._items) == 0

pilha_exemplo = Pilha()
pilha_exemplo.push(10)
pilha_exemplo.push(20)
pilha_exemplo.push(30)

print(f"\nNova Pilha está vazia? {pilha_exemplo.is_Empty()}")
print(f"Pop: {pilha_exemplo.pop()}")
print(f"Pop: {pilha_exemplo.pop()}")
pilha_exemplo.push(40)
print(f"Pop: {pilha_exemplo.pop()}")
print(f"Pop: {pilha_exemplo.pop()}")
print(f"Pilha está vazia? {pilha_exemplo.is_Empty()}")