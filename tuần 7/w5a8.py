def hamming_distance(x, y):
    return (x ^ y).bit_count()

x = int(input("Nhap x: "))
y = int(input("Nhap y: "))
print(hamming_distance(x, y))
