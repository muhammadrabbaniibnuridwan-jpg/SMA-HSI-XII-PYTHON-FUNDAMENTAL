
#jawaban 1
def buat_email(nama_pengguna, domain="coding.com"):
    # Menggabungkan nama pengguna dan domain, lalu mengubah ke lowercase
    email = f"{nama_pengguna}@{domain}".lower()
    return email

# Contoh pemanggilan fungsi
print(buat_email("Budi"))            
print(buat_email("Ani", "belajar.id"))  

#jawaban no 2
def kirim_paket(barang, tujuan, berat_kg, asuransi=False, express=False):
    print(f"Mengirim {barang} ke {tujuan}, berat: {berat_kg} kg")
    print(f"Express: {express}, Asuransi: {asuransi}")

# Pemanggilan fungsi
kirim_paket(barang="Buku", tujuan="Bandung", berat_kg=2, express=True)



#jawban no 3
def analisis_daftar(daftar_angka):
    total = sum(daftar_angka)
    jumlah_elemen = len(daftar_angka)
    rata_rata = total / jumlah_elemen if jumlah_elemen > 0 else 0
    return total, jumlah_elemen, rata_rata

# Memanggil fungsi dan unpack hasilnya
angka = [10, 20, 30, 40, 50]
total, jumlah, rata = analisis_daftar(angka)

# Menampilkan hasil
print(f"Total: {total}")
print(f"Jumlah elemen: {jumlah}")
print(f"Rata-rata: {rata}")


#jawaban no 4

def analisis_daftar(daftar_angka):
    """
    Menganalisis daftar angka dengan menghitung total, jumlah elemen, dan rata-rata.

    Args:
        daftar_angka (list of int or float): Daftar angka yang ingin dianalisis.

    Returns:
        tuple: Berisi tiga nilai:
            - total (int or float): Jumlah total dari semua angka dalam daftar.
            - jumlah_elemen (int): Jumlah elemen dalam daftar.
            - rata_rata (float): Nilai rata-rata dari angka-angka dalam daftar. Jika daftar kosong, nilai rata-rata 0.
    """
    total = sum(daftar_angka)
    jumlah_elemen = len(daftar_angka)
    rata_rata = total / jumlah_elemen if jumlah_elemen > 0 else 0
    return total, jumlah_elemen, rata_rata

help(analisis_daftar)

#jawaban no 5
# Fungsi lambda untuk menghitung luas lingkaran
luas_lingkaran_lambda = lambda radius: 3.14159 * (radius ** 2)

# Uji coba pemanggilan
print(luas_lingkaran_lambda(7))
