anoatual = int(input("Digite o ano atual: "))
anonas = int(input("Digite seu ano de nascimento: "))

if anoatual - anonas >= 16:
    print("Você pode votar esse ano!")
else:
    print("Você não pode votar esse ano!")