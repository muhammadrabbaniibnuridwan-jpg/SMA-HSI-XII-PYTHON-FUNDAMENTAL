#latihan 11

#jawban no 1
isi_puisi = input("Masukkan puisi")
nama_file = input('masukan nama file yang ingin dibuka: ') + ".txt"

try :
    with open(nama_file, 'r', encoding='utf-8') as file:
        lines = file.readlines()
        for line in lines:
            print(f"{line.upper()}\n")
        
except FileNotFoundError :
    print(f"erro: file ' {nama_file}'tidak di temukan.")



#jawaban no 2 

nama_file = input("Masukkan nama file mbox-short.txt: ")
total = 0.0
jumlah = 0
try:
    with open(nama_file, 'r', encoding='utf-8') as file:
        for baris in file:
            if baris.startswith("X-DSPAM-Confidence:"):   # deteksi baris target
                # ambil bagian setelah ":" dan bersihkan spasi
                bagian_angka = baris.split(":", 1)[1].strip()
                try:
                    angka = float(bagian_angka)          # konversi ke float (bisa raise ValueError)
                    total += angka
                    jumlah += 1
                except ValueError:
                    # bila terjadi baris aneh seperti "X-DSPAM-Confidence: abc"
                    print(f"Peringatan: nilai tidak valid pada baris: {baris.strip()}")

    if jumlah > 0:
        rata_rata = total / jumlah
        print(f"Total: {total}")
        print(f"Jumalah: {jumlah}")
        print(f"Rata-rata spam confidence {total} / {jumlah} = {rata_rata:.4f}")
    else:
        print("Tidak ditemukan data 'X-DSPAM-Confidence:'.")
except FileNotFoundError:
    print(f"Error: File '{nama_file}' tidak ditemukan.")



#jawaban no 3

nama_file = input("Masukkan nama file: ")

# Kita pakai lower() agar perbandingan tidak case-sensitive
if nama_file.lower() == "na na boo boo":
    print("NA NA BOO BOO TO YOU - You have been punk'd!")
else:
    try:
        with open(nama_file, 'r', encoding='utf-8') as file:
            for baris in file:
                print(baris.strip())
    except FileNotFoundError:
        print(f"Error: File '{nama_file}' tidak ditemukan.")

