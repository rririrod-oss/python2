a = float(input("a : "))
b = float(input("b : "))
c = float(input("c : "))

if a == 0 or b == 0 or c == 0:
    print("nul")
else:
    negatifs = (a < 0) + (b < 0) + (c < 0)
    if negatifs % 2 == 1:
        print("négatif")
    else:
        print("positif")