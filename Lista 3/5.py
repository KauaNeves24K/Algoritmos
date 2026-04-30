x = int(input("Digite a quantidade de números que deseja digitar: "))
i = 1
n = 0
soma = 0

while i <= x:
    n = int(input(f"Digite o {i}° valor: "))
    soma = soma + n
    i += 1
print(soma)