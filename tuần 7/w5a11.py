def is_product_divisible_by_10(a, b):
    return (a * b) % 10 == 0

a = int(input("Nhap a: "))
b = int(input("Nhap b: "))
print(is_product_divisible_by_10(a, b))
