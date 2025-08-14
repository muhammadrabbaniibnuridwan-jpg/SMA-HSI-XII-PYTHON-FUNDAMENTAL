#jawban no 1

s = "Belajar Python itu Menyenangkan"

# Karakter pertama (indeks 0)
print("Karakter pertama:", s[0])  # Output: 'B'

# Karakter terakhir (indeks -1)
print("Karakter terakhir:", s[-1])  # Output: 'n'

# Karakter spasi pertama (di indeks 7)
print("Spasi pertama:", s[7])  # Output: ' '

s = "Belajar Python itu Menyenangkan"
#jawaban no 2
print("Python:", s[8:14])

print("Menyenangkan:", s[20:])

print("Belajar:", s[:7])


#jawabn no 3
kata = input("Masukkan sebuah kata: ")
dibalik = kata[::-1]
print("Kata dibalik:", dibalik)

if kata.lower() == dibalik.lower():
    print("Ini adalah palindrom!")
else:
    print("Bukan palindrom.")


#jawban no 4
kalimat = "BPrOaGikRtoAdMiItMuINtuGhpPyYcThHoOnN"
kode_rahasia = kalimat[::3]
print("Kode rahasia:", kode_rahasia)


#jawban no 5
nama_salah = "dUDI sANTOSO"

# Perbaiki: huruf pertama kapital, sisanya kecil per kata
nama_benar = nama_salah[0].upper() + nama_salah[1:4].lower() + " " + nama_salah[5].upper() + nama_salah[6:].lower()
print("Nama benar:", nama_benar)


