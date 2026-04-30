i = 0
idade = 1
maior = 0
menor = 0
mediamenor = 0

print("Digite 0 quando terminar de informar as idades e realizar as operações")
while idade != 0:
    idade = int(input("Digite a idade: "))
    if idade >= 18 and idade != 0:
        maior = maior + idade
    elif idade <= 18 and idade != 0:
        menor = menor + idade
        i += 1
        
mediamenor = menor/(i)
print(f"A soma das pessoas maiores é {maior}, e media das menores é {mediamenor}")