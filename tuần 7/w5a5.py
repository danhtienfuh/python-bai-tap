def find_first_k(numbers, k):
    for i in range(len(numbers)):
        if numbers[i] == k:
            return i
    return -1

numbers = list(map(int, input("Nhap danh sach so nguyen: ").split()))
k = int(input("Nhap k: "))
print(find_first_k(numbers, k))
