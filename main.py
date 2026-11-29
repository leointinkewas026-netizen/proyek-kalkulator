def tambah(a, b):
    return a + b


def kurang(a, b):
    return a - b


def kali(a, b):
    return a * b


def bagi(a, b):
    if b == 0:
        return "Error: tidak bisa dibagi nol"
    return a / b


def pangkat(a, b):
    return a ** b


def sisa_bagi(a, b):
    if b == 0:
        return "Error: tidak bisa dibagi nol"
    return a % b


def tampilkan_menu():
    print("\n=== KALKULATOR ===")
    print("1. Tambah")
    print("2. Kurang")
    print("3. Kali")
    print("4. Bagi")
    print("5. Pangkat")
    print("6. Sisa bagi")
    print("0. Keluar")


def main():
    while True:
        tampilkan_menu()
        pilihan = input("Pilih menu: ")

        if pilihan == "0":
            print("Terima kasih!")
            break

        if pilihan not in ["1", "2", "3", "4", "5", "6"]:
            print("Menu tidak valid.")
            continue

        try:
            a = float(input("Angka pertama: "))
            b = float(input("Angka kedua: "))
        except ValueError:
            print("Input harus angka.")
            continue

        if pilihan == "1":
            print("Hasil:", tambah(a, b))
        elif pilihan == "2":
            print("Hasil:", kurang(a, b))
        elif pilihan == "3":
            print("Hasil:", kali(a, b))
        elif pilihan == "4":
            print("Hasil:", bagi(a, b))
        elif pilihan == "5":
            print("Hasil:", pangkat(a, b))
        elif pilihan == "6":
            print("Hasil:", sisa_bagi(a, b))


if __name__ == "__main__":
    main()