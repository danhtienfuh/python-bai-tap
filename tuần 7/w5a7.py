def calculator(num1, num2, operator):
    if operator == "+":
        result = num1 + num2
    elif operator == "-":
        result = num1 - num2
    elif operator == "*":
        result = num1 * num2
    elif operator == "/":
        if num2 == 0:
            return "Khong the chia cho 0"
        result = num1 / num2
    else:
        return "Toan tu khong hop le"
    return round(result, 2)

num1 = float(input("Nhap num1: "))
num2 = float(input("Nhap num2: "))
operator = input("Nhap toan tu (+, -, *, /): ")
print(calculator(num1, num2, operator))
