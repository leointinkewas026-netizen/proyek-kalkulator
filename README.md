# Happy Coding - Kalkulator Sederhana

## Pendahuluan

Program ini adalah kalkulator yang berjalan di terminal.
Pengguna memilih menu, lalu memasukkan dua angka.
Program menampilkan hasilnya, lalu menu muncul kembali.

Program juga memeriksa kesalahan, yaitu:
- masukan yang bukan angka,
- menu yang tidak valid,
- pembagian dengan nol.

Program dibuat oleh tiga anggota memakai Git dan GitHub.
Kami memakai fitur branch dan pull request.
Mata kuliah: Pengenalan Pemrograman, Universitas Sam Ratulangi, Manado. Dosen: Rendy Syahputra, S.Kom., M.Kom.

## Fitur Utama


| Menu | Fungsi | Contoh Masukan | Hasil |
|------|--------|----------------|-------|
| 1 | Penjumlahan | 5 dan 3 | 8.0 |
| 2 | Pengurangan | 5 dan 3 | 2.0 |
| 3 | Perkalian | 4 dan 5 | 20.0 |
| 4 | Pembagian | 10 dan 4 | 2.5 |
| 5 | Perpangkatan | 2 dan 3 | 8.0 |
| 6 | Sisa bagi | 10 dan 3 | 1.0 |
| 0 | Keluar | - | - |
 
Pembagian dan sisa bagi dengan angka kedua 0 menampilkan pesan `Error: tidak bisa dibagi nol.`

## Panduan Instalasi

**Persiapan (cukup satu kali)**
 
1. Pasang Python dari [python.org/downloads](https://www.python.org/downloads/).
   Saat instalasi, centang **Add Python to PATH**. Cek dengan:
 
   ```bash
   python --version
   ```
 
2. Pasang Git dari [git-scm.com/downloads](https://git-scm.com/downloads). Cek dengan:
 
   ```bash
   git --version
   ```
 
**Mengunduh program**
 
3. Buka terminal, lalu salin repositori:
 
   ```bash
   git clone https://github.com/leointinkewas026-netizen/proyek-kalkulator.git
   ```
 
4. Masuk ke folder program:
 
   ```bash
   cd proyek-kalkulator
   ```
 
Program tidak memerlukan library tambahan.

## Panduan Menjalankan

Jalankan perintah ini di terminal:
 
```bash
python main.py
```
 
Cara memakai:
 
1. Ketik nomor menu, lalu tekan Enter.
2. Ketik angka pertama, lalu tekan Enter.
3. Ketik angka kedua, lalu tekan Enter.
4. Hasil tampil, lalu menu muncul lagi.
5. Ketik `0` untuk keluar.
 
Contoh tampilan:
 
```
Pilih menu: 1
Angka pertama: 5
Angka kedua: 3
Hasil: 8.0
```
 
Jika muncul pesan `python is not recognized`, tutup terminal lalu buka lagi.
Jika masih muncul, pasang ulang Python dan pastikan **Add Python to PATH** dicentang.

## Dokumentasi Teknis


### Flowchart
 
```mermaid
flowchart TD
    A([Mulai]) --> B[Tampilkan menu]
    B --> C[/Input nomor menu/]
    C --> D{Menu = 0?}
    D -->|Ya| Z([Selesai])
    D -->|Tidak| E{Menu valid 1-6?}
    E -->|Tidak| X1[Tampilkan pesan menu tidak valid]
    E -->|Ya| F[/Input angka pertama dan kedua/]
    F --> G{Input angka valid?}
    G -->|Tidak| X2[Tampilkan pesan input bukan angka]
    G -->|Ya| H{Menu apa?}
    H -->|1| P1[a + b]
    H -->|2| P2[a - b]
    H -->|3| P3[a * b]
    H -->|5| P5[a ** b]
    H -->|4 atau 6| I{b = 0?}
    I -->|Ya| X3[Tampilkan Error: tidak bisa dibagi nol]
    I -->|Tidak| P4[a / b atau a % b]
    P1 --> R[/Tampilkan hasil/]
    P2 --> R
    P3 --> R
    P5 --> R
    P4 --> R
    R --> B
    X1 --> B
    X2 --> B
    X3 --> B
```
 
### Penjelasan Alur
 
1. Program menampilkan menu dan meminta nomor menu.
2. Jika menu `0`, program selesai.
3. Jika menu tidak valid, program menampilkan pesan lalu kembali ke menu.
4. Program meminta dua angka. Jika bukan angka, program menampilkan pesan lalu kembali ke menu.
5. Program menghitung sesuai menu yang dipilih.
6. Untuk pembagian dan sisa bagi, program cek dulu apakah angka kedua 0. Jika ya, muncul pesan error.
7. Hasil ditampilkan, lalu menu muncul lagi.
 
### Pembagian Kontribusi
 
| Anggota | Branch | Kontribusi |
|---------|--------|------------|
| Leointin Sevanya Kewas | `fitur-dasar` | Membuat repositori, kerangka program, menu, serta fitur penjumlahan dan pengurangan |
| Marcello Darryl Rompis | `fitur-kali-bagi` | Mengerjakan fitur perkalian dan pembagian |
| Missael Eyzzer Marlon Majumba | `fitur-pangkat-sisa` | Mengerjakan fitur perpangkatan dan sisa bagi |

## Daftar Kontributor

| No | Nama | NIM | Akun GitHub | Keterangan |
|----|------|-----|-------------|------------|
| 1 | Leointin Sevanya Kewas | 260211060112 | [leointinkewas026-netizen](https://github.com/leointinkewas026-netizen) | Project Maintainer |
| 2 | Marcello Darryl Rompis | 260211060036 | [marcellorompis026-png](https://github.com/marcellorompis026-png) | Kontributor |
| 3 | Missael Eyzzer Marlon Majumba | 260211060051 | [missaelmajumba026-cpu](https://github.com/missaelmajumba026-cpu) | Kontributor |
