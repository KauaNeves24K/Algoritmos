dia = "Segunda"

match dia:
    case "Segunda" | "Terça" | "Quarta" | "Quinta" | "Sexta":
        print("Tem aula")
    case "Sábado" | "Domingo":
        print("Sem aula:( ")
    case _: #valor padrão
        print("Informe um dia válido")
        

numero = 2

match numero:
    case numero if numero < 0:
        print("Número negativo")
    case numero if numero %2 == 0:
        print(f"{numero} é um número par positivo")
    case numero:
        print(f"{numero} é um número ímpar positivo")