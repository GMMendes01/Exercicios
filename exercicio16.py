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

def verificar_balanceamento(expressao):
    pilha = Pilha()
    mapa = {")": "(", "}": "{", "]": "["}
    
    for char in expressao:
        if char in "([{":
            pilha.push(char)
        elif char in ")]}":
            if pilha.is_Empty():
                return False
            top_element = pilha.pop()
            if mapa[char] != top_element:
                return False
    
    return pilha.is_Empty()

expressao1 = "({[a + b] * c})"
expressao2 = "((a + b)) * (c - d)"
expressao3 = "([a + b)}"

print(f"Expressão '{expressao1}': Balanceada? {verificar_balanceamento(expressao1)}")
print(f"Expressão '{expressao2}': Balanceada? {verificar_balanceamento(expressao2)}")
print(f"Expressão '{expressao3}': Balanceada? {verificar_balanceamento(expressao3)}")