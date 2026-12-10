# Afra Nur Haerani Haeba
# 065002600035

class Mahasiswa:

    total_mahasiswa = 0

    def __init__(self, nama, NIM, akt):
        self.nama = nama
        self.NIM = NIM
        self.akt = angkatan
        Mahasiswa.total_mahasiswa +=1

    def tampilan(self):
        print(f'''Nama: {self.nama}
NIM: {self.NIM}
Angkatan: {self.akt}''')

nama = input("Masukkan Namamu: ")
NIM = input("Masukkan NIM kamu: ")
angkatan = input("Masukkan Tahun Angkatanmu: ")
mhs = Mahasiswa(nama, NIM, angkatan)
mhs.tampilan()
print(f"Total Mahasiswa: {Mahasiswa.total_mahasiswa}")
