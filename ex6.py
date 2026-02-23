import math

print("calculado de baskhara")
a = float(input("Digite o valor de A: "))
b = float(input("Digite o valor de B: "))
c = float(input("Digite o valor de C: "))

# calculando o delta
delta = (b ** 2 ) - (4 * a * c)
print(f"n\delta = {delta}")

if a == 0:
    print("O valor de A não pode ser zero na equação do 2° grau. ")
elif delta < 0:
    print("A equação não possui raizes reias( delta negativo )")
else: 
    x1 = (-b + math.sqrt(delta) / (2 * a))
    x2 = (-b - math.sqrt(delta) / (2 * a))
    
print(f"Raiz x1: {x1:.2f}")
print(f"Raiz x2: {x2:.2f}")