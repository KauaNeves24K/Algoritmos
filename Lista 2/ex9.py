idade = int(input("Digite sua idade: "))
peso = int(input("Digite seu peso: "))

if idade >= 18 and idade <= 69 and peso >= 50:
    print("Você pode doar sangue")
else:
    print("Você não pode doar sangue")