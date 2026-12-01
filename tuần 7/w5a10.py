def is_isomorphic(a, b):
    if len(a) != len(b):
        return False
    map_ab = {}
    map_ba = {}
    for char_a, char_b in zip(a, b):
        if char_a in map_ab and map_ab[char_a] != char_b:
            return False
        if char_b in map_ba and map_ba[char_b] != char_a:
            return False
        map_ab[char_a] = char_b
        map_ba[char_b] = char_a
    return True

a = input("Nhap chuoi a: ")
b = input("Nhap chuoi b: ")
print(is_isomorphic(a, b))
