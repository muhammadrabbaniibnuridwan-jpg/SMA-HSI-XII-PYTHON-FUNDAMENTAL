# jawaban no 1
# Buat program yang meminta pengguna memasukkan judul buku yang mungkin diketik dengan huruf
# besar/kecil yang acak (misal: "aLaDiN dan LaMPu aJAib"). Programmu harus membersihkan spasi ekstra di
# awal/akhir dan mengubahnya ke format Title Case yang benar.
judul = "aLaDiN dan LaMPu aJAib"
judul_baru = judul.strip().title()
print(judul_baru)

#jawaban no 2

email = "muhammmadrabbani@gmail.com"

# Cek apakah mengandung '@' dan diakhiri dengan '.com' atau '.co.id'
if "@" in email and (email.endswith(".com") or email.endswith(".co.id")):
    print("Email valid")
else:
    print("Email tidak valid")


#jawban no 3
# Program Sensor Kata

kalimat = input("Masukkan kalimat: ")
kata_sensor = input("Masukkan kata yang ingin disensor: ")

# Ganti semua kemunculan kata_sensor dengan ***
kalimat_sensor = kalimat.replace(kata_sensor, "***")

print("Hasil sensor:", kalimat_sensor)


#jawabn no 4
# Meminta input dari pengguna
nama_organisasi = input("Masukkan nama organisasi: ")

# 1. Memecah input menjadi list kata-kata
kata_kata = nama_organisasi.split()

# 2. Mengambil huruf pertama dari setiap kata
huruf_pertama = [kata[0] for kata in kata_kata]

# 3. Menggabungkan huruf-huruf menjadi string kapital
akronim = ''.join(huruf_pertama).upper()

# Output
print("Akronim:", akronim)


#jawabn no 5
import re

# Program URL Slug Generator

# Input judul artikel
judul = input("Masukkan judul artikel: ")

# 1. Ubah semua huruf menjadi kecil
judul = judul.lower()

# 2. Ganti spasi dengan tanda hubung
judul = judul.replace(" ", "-")

# 3. (Bonus) Hapus semua karakter selain huruf, angka, dan tanda hubung
slug = re.sub(r'[^a-z0-9\-]', '', judul)

# Output
print("Slug URL:", slug)






