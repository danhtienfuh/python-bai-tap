def compute(a, b, op):
    if op == "+":
        return a + b
    if op == "-":
        return a - b
    if op == "*":
        return a * b
    if op == "/":
        if b == 0:
            return "Khong the chia cho 0"
        return a / b
    return "Toan tu khong hop le"

a = float(input("Nhap a: "))
b = float(input("Nhap b: "))
op = input("Nhap op (+, -, *, /): ")
print(compute(a, b, op))
