class teste1:
    def __init__(self,teste):
        self.teste = teste
        print(f"Executando init para o objeto no endereco: {hex(id(self))}")
    def demonstra(self):
        print(f"executando demonstracao para o objeto no endereco: {hex(id(self))}")

a = teste1(2)
b = teste1(3)
        
print(f"endereco A: {hex(id(a))}")
print(f"endereco A: {hex(id(b))}") 
print(f"sao o mesmo objeto? {a is b}")

print("-" * 30)
a.demonstra()
b.demonstra()

class teste2:
    _instance = None

    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            print("(__new__): alocando nova memoria <> <> <>")
            cls._instance = super().__new__(cls)
        else:
            print("(__new__) objeto ja existe. MORRA. MORRA AGORA. reciclando memoria <> <> <>")
        
        return cls._instance
    
    def __init__(self,teste):
        print(f"(__init__): inicializando objeto no endereco {hex(id(self))}")

        self.teste = teste
        print(f"executando init para o objeto no endereco: {hex(id(self))}")
    
    def demonstra(self):
        print(f"Executando demonstracao para o objeto no endereco: {hex(id(self))} valor {self.teste}") 

print("tentativa 1: criando objeto 'a' ")
a = teste2(2)

print("\ntentativa 2:criando objeto 'b' ")
b = teste2(3)

print("\n" + "*"*40)
print(f"endereco a: {hex(id(a))}")
print(f"endereco b: {hex(id(b))}")
print(f"sao o mesmo objeto na memoria? {a is b}")

print("-" * 40)
a.demonstra()
b.demonstra()
    
