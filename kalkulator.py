print("Kalkulator Sederhana")
print(25*"=")

def konfirmasi():
    while True:
        pilihan = input("Apakah Anda ingin melakukan operasi lain? (y/t): ")
        print(25*"=")
        if pilihan == "y" or pilihan == "Y":
            return True
        elif pilihan == "t" or pilihan == "T":
            print("Terima kasih telah menggunakan kalkulator sederhana ini.")
            return False
        else:
            print("Input yang anda masukkan salah harap masukkan 'y' atau 't'")

def penjumlahan():
        num1 = float(input("Masukkan angka pertama: "))
        num2 = float(input("Masukkan angka kedua: "))
        operasi = num1 + num2
        print("Hasil penjumlahan: ", operasi)
        print(25*"=")

def pengurangan():
        num1 = float(input("Masukkan angka pertama: "))
        num2 = float(input("Masukkan angka kedua: "))
        operasi = num1 - num2
        print("Hasil pengurangan: ", operasi)
        print(25*"=")

def perkalian():
        num1 = float(input("Masukkan angka pertama: "))
        num2 = float(input("Masukkan angka kedua: "))
        operasi = num1 * num2
        print("Hasil perkalian: ", operasi)
        print(25*"=")

def pembagian():
        num1 = float(input("Masukkan angka pertama: "))
        num2 = float(input("Masukkan angka kedua: "))
        if num2 == 0:
            print("Error: Pembagian dengan nol tidak diperbolehkan.")
            konfirmasi()
        operasi = num1 / num2
        print("Hasil pembagian: ", operasi)
        print(25*"=")

def Kalkulator():
    while True:
        print("Pilih operasi yang diinginkan: ")
        print("1. Penjumlahan")
        print("2. Pengurangan")
        print("3. Perkalian")
        print("4. Pembagian")

        while True:
             isi = input("Masukkan pilihan (1/2/3/4): ")
             if isi in ['1', '2', '3', '4']:
                  isi = int(isi)
                  break
             else:
                  print("Input yang Anda masukkan salah, harap masukkan angka 1-4.")

        print(25*"=")
        
        if isi == 1:
            penjumlahan()
        elif isi == 2:
            pengurangan()
        elif isi == 3:
            perkalian()
        elif isi == 4:
            pembagian()
        else:
             print("Input yang ada masukkan salah harap masukkan angka 1-4")
             continue
        
        if not konfirmasi():
             break

Kalkulator()