
#jawaban no 1

with open("log_kegiatan.txt", "a") as file:
    
    kegiatan = input("Masukkan kegiatan yang baru saja dilakukan: ")

    file.write(kegiatan + "\n")

print("Kegiatan berhasil dicatat di log_kegiatan.txt!")

#jawabn no 2
sumber_text = "sumber.txt"
file_tujuan = "salinan.txt"
isi = ""

with open(sumber_text, "r") as sumber:
    isi = sumber.read() 


with open(file_tujuan, "w") as salinan:
    salinan.write(isi)  

print("Penyalinan selesai! File salinan.txt telah dibuat.",file_tujuan)

#jawban no 3
import os


nama_file = input("Masukkan nama file yang ingin dihapus: ")

# Mengecek apakah file ada
if os.path.exists(nama_file):
    konfirmasi = input(f"Anda yakin ingin menghapus '{nama_file}'? (y/n): ").lower()

    if konfirmasi == "y":
        os.remove(nama_file)
        print(f"File '{nama_file}' berhasil dihapus.")
    else:
        print("Penghapusan dibatalkan.")
else:
    print(f"File '{nama_file}' tidak ditemukan.")