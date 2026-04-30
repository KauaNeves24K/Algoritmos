n = int(input("Digite um número: "))

if n %2 == 0:
    n *= n
    print(f"O quadrado do número é {n}")
else:
    print("O número não é par")