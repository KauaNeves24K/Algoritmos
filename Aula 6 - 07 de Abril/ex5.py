def realizar_prova(tentativas=20, tempo=30): #valor padrao nos parametros
    print(f"Foram: {tentativas} tentativas no tempo de {tempo} minutos.")

realizar_prova() #Não passei parametro
realizar_prova(2) #parametro apenas no primeiro
realizar_prova(5, 120) #parametro nos dois