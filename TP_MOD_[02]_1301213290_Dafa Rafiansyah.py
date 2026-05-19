def tambah(a,b):
    return a + b;
def kurang(a,b):
    return a - b;
def kali(a,b):
    return a * b;
def bagi(a,b):
    return a/b;
print("Kalkulator Sederhana\n"
      "===========================\n"
      "NAMA : DAFA RAFIANSYAH\n"
      "NIM : 1301213290\n"
      "KELAS : IF-45-08\n"
      "===========================")
a = int(input("Masukkan variable pertama: "))
b = int(input("Masukkan variable kedua: "))
print("===========================")
print("Operasi\n"
      "1. Tambah\n"
      "2. Kurang\n"
      "3. Kali\n"
      "4. Bagi")
operasi = int(input("Pilih Operasi: "))
if operasi == 1:
    print("Hasil Penambahan = ", tambah(a,b))
elif operasi == 2:
    print("Hasil Pengurangan = ", kurang(a,b))
elif operasi == 3:
    print("Hasil Perkalian = ", kali(a,b))
elif operasi == 4:
    print("Hasil Pembagian = ", bagi(a,b))

      
      
