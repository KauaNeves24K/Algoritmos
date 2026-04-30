def somar(val1, val2):
    resultado = val1 + val2 #variavel local
    mostrar_resultado(resultado)
    
def mostrar_resultado(resul):
    print(resul) #Variavel local
    
valor1 = int(input("Digite o primeiro valor: "))
valor2 = int(input("Digite o segundo valor: "))
somar(valor1, valor2)
print("Acabou")