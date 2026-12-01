def sum_digits(n):
    total = 0
    while n > 0:
        total += n % 10
        n //= 10
    return total

n = int(input("Nhap so nguyen duong n: "))
print(sum_digits(n))
