# jawaban no 1

for i in range(0, 71, 7):
    print(i)

#jawawabn no 2
#Inisialisasi string awal
kalimat = "Python"

# Inisialisasi string kosong untuk menyimpan hasil
kalimat_terbalik = ""

# Loop melalui setiap huruf dalam kalimat
for huruf in kalimat:
    # Tambahkan huruf ke depan kalimat_terbalik
    kalimat_terbalik = huruf + kalimat_terbalik

# Tampilkan hasil
print("Hasil kebalikan:", kalimat_terbalik)

#jawaban no 3
jumlah = 0

# Loop dari 1 sampai 50
for angka in range(1, 51):
    if angka % 3 == 0 and angka % 5 == 0:
        jumlah += 1

# Cetak hasil
print("Jumlah angka yang habis dibagi 3 dan 5 dari 1 sampai 50 adalah:", jumlah)

#jawaban no 4

for i in range(5, 0, -1):  # Loop dari 5 ke 1 (mundur)
    for j in range(i):     # Cetak '*' sebanyak i kali
        print("*", end="") 
    print()  # Ganti baris setelah satu baris bintang selesai

#jawaban no 5

angka = int(input("Masukkan bilangan bulat positif: "))

if angka < 1:
    print("Angka harus lebih dari 0!")
else:
    hasil_faktorial = 1
    for i in range(1, angka + 1):
        hasil_faktorial *= i
    print(f"Faktorial dari {angka} adalah {hasil_faktorial}")
