def is_right_triangle(a, b, c):
    if a <= 0 or b <= 0 or c <= 0:
        return False
    sides = sorted([a, b, c])
    if sides[0] + sides[1] <= sides[2]:
        return False
    return sides[0] ** 2 + sides[1] ** 2 == sides[2] ** 2

a = float(input("Nhap a: "))
b = float(input("Nhap b: "))
c = float(input("Nhap c: "))
print(is_right_triangle(a, b, c))
