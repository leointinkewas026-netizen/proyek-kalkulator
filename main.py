def tambah(a, b):
    return a + b


def kurang(a, b):
    return a - b


def tampilkan_menu():
    print("\n=== KALKULATOR ===")
    print("1. Tambah")
    print("2. Kurang")
    print("0. Keluar")


def main():
    while True:
        tampilkan_menu()
        pilihan = input("Pilih menu: ")

        if pilihan == "0":
            print("Terima kasih!")
            break

        if pilihan not in ["1", "2"]:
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


if __name__ == "__main__":
    main()