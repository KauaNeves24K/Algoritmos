num1 = int(input("Digite o primeiro valor: "))
mem = num1
num1 = int(input("Digite o segundo valor: "))

if num1 < mem:
    mem = num1
    num1 = int(input("Digite o terceiro valor: "))
else:
    num1 = int(input("Digite o terceiro valor: "))

if num1 < mem:
    mem = num1
    num1 = int(input("Digite o quarto valor: "))
else:
    num1 = int(input("Digite o quarto valor: "))
    
if num1 < mem:
    print(f"O menor valor é {num1}")
else:
    print(f"O menor valor é {mem}")