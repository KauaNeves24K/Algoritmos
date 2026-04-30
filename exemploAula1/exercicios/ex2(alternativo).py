valorA = ""
valorB = ""
i = 0

while i < 100:
    valorA = valorB
    valorB = input("Digite um valor: ")
    
    print(f"O valor atual é {valorB}, o valor antigo é {valorA}")
    
    i += 1
