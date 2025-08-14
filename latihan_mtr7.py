

#jawaban no 1
counter = 10

while counter > 0:
    print(counter)
    counter -= 1  

print("Blastoff!")

#jawban no 2
angka_rahasia = 7

while True:

    tebakan = int(input("Tebak angka (1-10): "))

    if tebakan == angka_rahasia:
        print("Selamat, tebakan Anda benar!")
        break  
    else:
        print("Salah, coba lagi!")

# Setelah keluar dari loop
print("Terima kasih sudah bermain!")

#jawban no 3 

total = 0        
count = 0         

while True:
    user_input = input("Masukkan angka (atau ketik 'done' untuk selesai): ")

    if user_input.lower() == "done":
        break  

    try:
        angka = float(user_input) 
        total += angka            
        count += 1                
    except:
        print("Input tidak valid")
        continue  

if count > 0:
    rata_rata = total / count
    print("Total:", total)
    print("Jumlah angka yang dimasukkan:", count)
    print("Rata-rata:", rata_rata)
else:
    print("Tidak ada angka yang dimasukkan.")


    