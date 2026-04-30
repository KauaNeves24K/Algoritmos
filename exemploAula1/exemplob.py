valor = 2 #inteiro
valor2 = 3 
valor3 = "oito" #texto(string)
valor4 = 3.5 #float


print("Olá mundo!\n pula uma linha.")
#\n pula uma linha
print("Primeira linha")
print()
print("Segunda linha")

#posso indicar o tipo de dados que a variavel vai aceitar
nome: str = "Rogério"
idade: int = 35

#com f-string (moderno e limpo)
print(f"olá, {nome}. Você tem {idade} anos.")

#sem f-string (jeito antigo)
#concatenação(+):
print("Olá, " +nome+ ". Você tem " + str(idade) + " anos")

#virgulas no print:
print("Olá,", nome, "você tem", idade, "anos.")

#metodo .format():
print("Olá {}, você tem {} anos.".format(nome, idade))

print(f"Nome: {nome}, Idade: {idade}")

preço = 10
quantidade = 3

print(f"O total da compra é: R$ {preço * quantidade}")

nome = input("Digite o nome: ")
valor = int(input("Digite o valor: "))

print(f"O {nome} custa R${valor}")