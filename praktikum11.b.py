# Afra Nur Haerani Haeba
# 065002600035

class Mahasiswa:
    
    def __init__(self, nama, nilai):
        self.nama = nama
        self.nilai = nilai

    def getNama(self):
        return self.nama

    def getNilai(self):
        return self.nilai

    def setNama(self, nama_baru):
        self.nama = nama_baru

    def setNilai(self, nilai_baru):
        self.nilai = nilai_baru

    def tampilan(self):
        print(f'''Nama: {self.getNama()}
Nilai: {self.getNilai()}

''')

mhs = Mahasiswa(None, None)
pilihan = 0
while pilihan != 5:
    print('''===== Program OOP =====
1. Mendeklarasikan Objek
2. Menampilkan Objek
3. Mengubah Nilai Objek
4. Menghapus Objek
5. Keluar dari Program
''')
    pilihan = int(input("Masukkan Pilihan Berupa Angka (1/2/3/4/5): "))
        
    if pilihan == 1:
        nama = input("Masukkan Namamu: ")
        nilai = int(input("Masukkan Nilaimu: "))
        mhs = Mahasiswa(nama, nilai)
        print("Data Berhasil Ditambahkan")
        print()
        print()
    elif pilihan == 2:
        mhs.tampilan()
    elif pilihan == 3:
        if mhs.getNama() != None and mhs.getNilai() != None:
            ubah = input("Apa yang ingin diubah (Nama/Nilai): ")
            if ubah == "Nama":
                nama_baru = input("Masukkan Nama: ")
                mhs.setNama(nama_baru)
                print("Data Nama Berhasil Diubah")
            elif ubah == "Nilai":
                nilai_baru = int(input("Masukkan Nilai: "))
                mhs.setNilai(nilai_baru)
                print("Data Nilai Berhasil Diubah")
        else:
            print("Belum Ada Data Mahasiswa")
        print()
        print()
    elif pilihan == 4:
        mhs = Mahasiswa(None, None)
        print("Data Berhasil Dihapus")
        print()
        print()
    else:
        print("Terima Kasih Sudah Menggunakan Program Saya")
