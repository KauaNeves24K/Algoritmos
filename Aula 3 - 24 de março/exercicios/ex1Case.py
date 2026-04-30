idade = int(input("Digite sua idade: "))

match idade:
    case idade if idade >= 5 and idade <=7:
        print("Infantil")
    case idade if idade >= 8 and idade <=10:
        print("Juvenil")
    case idade if idade >= 11 and idade <=15:
        print("Adolescente")
    case idade if idade >= 16 and idade <=30:
        print("Adulto")
    case idade if idade > 30:
        print("Sênior")
    case idade:
        print("Sem categoria")