# jawaban no 1

# Definisi fungsi salam_pembuka
def salam_pembuka():
    print("==============================")
    print("Selamat Datang di Program Saya!")
    print("==============================")

# Memanggil fungsi beberapa kali
salam_pembuka()
salam_pembuka()
salam_pembuka()

#jawban no 2

def info_cuaca(kota, cuaca):
    print(f"Cuaca di kota {kota} hari ini {cuaca}.")

# Contoh pemanggilan fungsi
info_cuaca("Jakarta", "berawan")
info_cuaca("Bandung", "hujan")
info_cuaca("Surabaya", "cerah")

#jawaban no 3

def kubik(angka):
    return angka ** 3

# Memanggil fungsi dengan angka 4 dan menyimpan hasilnya ke variabel
hasil_kubik = kubik(4)

# Mencetak hasil kubik
print(hasil_kubik)

#jawaban no 4

# Definisi fungsi hitung_diskon
def hitung_diskon(harga_awal, persen_diskon):
    jumlah_diskon = harga_awal * (persen_diskon / 100)
    harga_akhir = harga_awal - jumlah_diskon
    return harga_akhir

# Contoh penggunaan fungsi
harga_awal = 200000  # Harga sebelum diskon
persen_diskon = 20   # Diskon 20%

harga_setelah_diskon = hitung_diskon(harga_awal, persen_diskon)

#  hasil
print(f"Harga setelah diskon: Rp{harga_setelah_diskon}")


# Meminta input dari pengguna
harga_input = float(input("Masukkan harga barang: "))
diskon_input = float(input("Masukkan persentase diskon (%): "))

# Memanggil fungsi dan menyimpan hasil
harga_setelah_diskon = hitung_diskon(harga_input, diskon_input)

# Menampilkan hasil
print(f"Harga setelah diskon: Rp{harga_setelah_diskon}")

# jawaban no 5

def fahrenheit_ke_celsius(temp_f):
    # Menghitung suhu dalam Celsius
    temp_c = (temp_f - 32) * 5 / 9
    return temp_c

# Memanggil fungsi dengan nilai 98.6
hasil_celsius = fahrenheit_ke_celsius(98.6)

# Mencetak hasil konversi
print(f"98.6 derajat Fahrenheit = {hasil_celsius:.2f} derajat Celsius")