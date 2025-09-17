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

def decimal_para_binario(decimal):
    if decimal == 0:
        return "0"
        
    pilha = Pilha()
    
    while decimal > 0:
        resto = decimal % 2
        pilha.push(resto)
        decimal //= 2
        
    binario = ""
    while not pilha.is_Empty():
        binario += str(pilha.pop())
        
    return binario

num_decimal = 25
print(f"\nNúmero decimal: {num_decimal}")
num_binario = decimal_para_binario(num_decimal)
print(f"Número binário (Pilha): {num_binario}")

num_decimal = 10
print(f"Número decimal: {num_decimal}")
num_binario = decimal_para_binario(num_decimal)
print(f"Número binário (Pilha): {num_binario}")