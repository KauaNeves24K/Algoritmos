i = 1
valor = []

while i < 5:
    valordig = int(input(f"Digite {i}º número: "))
    valor.append(valordig)
    i += 1

media = (valor[0] + valor[1] + valor[2] + valor[3])//4

print(f"A média é {media}")