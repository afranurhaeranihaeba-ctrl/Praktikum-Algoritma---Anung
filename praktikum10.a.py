# Afra Nur Haerani Haeba
# 065002600035

def selection_sort(data):
    for i in range(len(data)):
        min_index = i
        for j in range(i + 1, len(data)):
            if data[j] < data[min_index]:
                min_index = j
        data[i], data[min_index] = data[min_index], data[i]
    return data

def binary_search(data, target):
    selection_sort(data)
    low = 0
    high = len(data) - 1
    while low <= high:
        mid = (low + high) // 2
        if data[mid] == target:
            return mid
        elif data[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1

angka = [45, 12, 78, 23, 9, 56, 34]
print("List sebelum diurutkan:", angka)
cari = int(input("Masukkan angka yang ingin dicari: "))
hasil = binary_search(angka, cari)
print("List setelah diurutkan:", angka)
if hasil != -1:
    print(f"Angka {cari} ditemukan pada indeks ke-{hasil}")
else:
    print(f"Angka {cari} tidak ditemukan")
