espec = []
n = 0
i = 1

while i <= 10:
    n = int(input(f"Digite o {i}° número: "))
    i+=1
    if n < 85 and n > 25:
        espec.append(n)
        
print(sorted(espec))