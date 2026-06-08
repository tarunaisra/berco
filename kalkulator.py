def main():
    print("Kalkulator sederhana")
    try:
        a = float(input("Masukkan angka pertama: "))
        b = float(input("Masukkan angka kedua: "))
    except ValueError:
        print("Input tidak valid. Gunakan angka.")
        return

    print("Pilih operasi:")
    print("1. Tambah")
    print("2. Kurang")
    print("3. Kali")
    print("4. Bagi")

    operasi = input("Masukkan nomor operasi (1-4): ")

    if operasi == "1":
        hasil = a + b
        simbol = "+"
    elif operasi == "2":
        hasil = a - b
        simbol = "-"
    elif operasi == "3":
        hasil = a * b
        simbol = "*"
    elif operasi == "4":
        if b == 0:
            print("Tidak bisa membagi dengan nol.")
            return
        hasil = a / b
        simbol = "/"
    else:
        print("Pilihan operasi tidak valid.")
        return

    print(f"Hasil: {a} {simbol} {b} = {hasil}")
    print("hello world")


if __name__ == "__main__":
    main()
