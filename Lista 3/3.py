valor = []

i = 1

while i <= 5:
    n = int(input(f"Digite o {i}° valor: "))
    valor.append(n)
    i += 1

cresc = sorted(valor)
valor.sort(reverse=True)
print(f"Números em ordem crescente: {cresc}")
print(f"Números em ordem decrescente: {valor}")