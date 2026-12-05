# Afra Nur Haerani Haeba
# 065002600035

def bubble_sort(data, n=0):
    if n == 0:
        n = len(data)
    if n <= 1:
        return data
    for i in range(n-1):
        if data[i] > data[i+1]:
            data[i], data[i+1] = data[i+1], data[i]
    return bubble_sort(data, n-1)

angka = [45, 12, 78, 23, 9, 56, 34]
print("Sebelum sorting:", angka)
bubble_sort(angka)
print("Setelah sorting:", angka)
