idade = int(input("Digite sua idade: "))
sexo = input("Digite M para sexo masculino ou F para o sexo feminino: ")

if idade == 18 and (sexo == "M" or sexo == "m") :
    print("Você tem que se alistar")
else:
    print("Você não precisa se alistar")