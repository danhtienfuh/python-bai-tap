def swap(a, b):
    return b, a

a = int(input("Nhap a: "))
b = int(input("Nhap b: "))
a, b = swap(a, b)
print("a =", a)
print("b =", b)
