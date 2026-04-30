num1 = int(input("Digite três valores: "))
num2 = int(input())
num3 = int(input())

if num1 < num2 and num1 < num3:
    print(f"O menor valor é {num1}")
elif num2 < num3:
    print(f"O menor valor é {num2}")
else:
    print(f"O menor valor é {num3}")