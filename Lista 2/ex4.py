num1 = int(input("Digite três valores: "))
num2 = int(input())
num3 = int(input())

if num1 < num2 and num1 < num3:
    me = num1
    if num2 < num3:
        print(f"Os menores valores são {num2} e {me}")
    else:
        print(f"Os menores valores são {num3} e {me}")
elif num2 < num3 and num2 < num1:
    me = num2
    if num3 < num1:
        print(f"Os menores valores são {num3} e {me}")
    else:
        print(f"Os menores valores são {num1} e {me}")
else:
    me = num3
    if num2 < num1:
        print(f"Os menores valores são {num2} e {me}")
    else:
        print(f"Os menores valores são {num1} e {me}")