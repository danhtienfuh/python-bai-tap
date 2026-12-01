def divide_with_remainder(dividend, divisor):
    if divisor == 0:
        raise ValueError("Divisor khong duoc bang 0")
    q = dividend // divisor
    r = dividend - divisor * q
    return q, r

dividend = int(input("Nhap dividend: "))
divisor = int(input("Nhap divisor: "))
print(divide_with_remainder(dividend, divisor))
