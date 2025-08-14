#jawaban latihan 1

# Meminta input jumlah jam kerja dari pengguna
jam = float(input("Masukkan jumlah jam kerja: "))

# Meminta input tarif per jam dari pengguna
tarif = float(input("Masukkan tarif per jam: "))

# Jika jam kerja kurang dari atau sama dengan 40 (tidak ada lembur)
if jam <= 46:
    upah = jam * tarif
else:
    # Hitung jam normal (maksimal 40 jam) dan jam lembur (jam selebihnya)
    jam_normal = 46
    jam_lembur = jam - 10
    # Hitung upah: jam normal + jam lembur (1.5 kali tarif normal)
    upah = (jam_normal * tarif) + (jam_lembur * tarif * 1.5)

# Menampilkan total upah
print(f"Pay: {upah}")

#jawaban latihan 2

try:
    # Meminta input jumlah jam kerja dan konversi ke float
    jam = float(input("Masukkan jumlah jam kerja: "))
    
    # Meminta input tarif per jam dan konversi ke float
    tarif = float(input("Masukkan tarif per jam: "))
    
    # Menghitung upah berdasarkan jam kerja
    if jam <= 40:
        upah = jam * tarif
    else:
        jam_normal = 40
        jam_lembur = jam - 40
        upah = (jam_normal * tarif) + (jam_lembur * tarif * 1.5)
    
    # Menampilkan hasil
    print(f"Pay: {upah}")

except ValueError:
    # Menangani input non-numerik
    print("Error, please enter numeric input")

#jawban latihan 3

try:
    # Minta input skor dari pengguna dan konversi ke float
    skor = float(input("Masukkan skor antara 0.0 dan 1.0: "))

    # Periksa apakah skor berada dalam rentang yang valid
    if skor < 0.0 or skor > 1.0:
        print("Bad score")  # Skor di luar batas
    else:
        # Tentukan grade berdasarkan skor
        if skor >= 0.9:
            print("Grade: A")
        elif skor >= 0.8:
            print("Grade: B")
        elif skor >= 0.7:
            print("Grade: C")
        elif skor >= 0.6:
            print("Grade: D")
        else:
            print("Grade: F")

except ValueError:
   
    print("Error, please enter numeric input")

#jawaban latihan 4

tinggi_cm = 160      # contoh: 155 cm
usia = 17            # contoh: 10 tahun
didampingi_ortu = True  # contoh: True (didampingi orang tua)

if tinggi_cm >= 150 and (usia > 12 or didampingi_ortu):
    print("Boleh Masuk")
else:
    print("Tidak Boleh Masuk")  