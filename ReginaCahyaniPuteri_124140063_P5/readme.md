
# Sistem Manajemen Perpustakaan Sederhana

## Identitas Mahasiswa

- **Nama:** Regina Cahyani Puteri
- **NIM:** 124140063
- **Kelas Praktikum:** RA

## Deskripsi Program

Sistem Manajemen Perpustakaan Sederhana merupakan program berbasis Python yang digunakan untuk mengelola koleksi buku dan majalah dalam sebuah perpustakaan. Program ini dibuat dengan menerapkan konsep Object-Oriented Programming (OOP) untuk mengorganisasikan data dan fungsi ke dalam beberapa class.

Melalui program ini, pengguna dapat menambahkan buku dan majalah ke dalam koleksi perpustakaan, menampilkan katalog, mencari item berdasarkan ID atau judul, serta melihat status ketersediaan dan peminjaman item.

## Penerapan Konsep OOP

| Konsep OOP | Penerapan dalam Program |
|---|---|
| **Class** | Program menggunakan class `LibraryItem`, `Book`, `Magazine`, dan `Library` untuk mengelompokkan atribut dan method sesuai fungsinya. |
| **Inheritance** | Class `Book` dan `Magazine` mewarisi class `LibraryItem` menggunakan inheritance. Keduanya menggunakan atribut dan method dari parent class serta memiliki atribut tambahan masing-masing. |
| **Encapsulation** | Encapsulation diterapkan menggunakan protected attribute (`_item_id`, `_judul`, `_tahun_terbit`) dan private attribute (`__is_dipinjam` serta `__koleksi`) untuk membatasi akses langsung terhadap data. |
| **Polymorphism** | Polymorphism diterapkan melalui method `get_detail()` yang diimplementasikan pada class `Book` dan `Magazine`. Method tersebut memiliki nama yang sama, tetapi menghasilkan informasi berbeda sesuai jenis item. |
| **Abstraction** | Abstraction diterapkan melalui abstract class `LibraryItem` menggunakan modul `ABC` dan `abstractmethod`. Method abstract `get_detail()` wajib diimplementasikan oleh setiap subclass. |
| **Property Decorator** | Property decorator `@property` diterapkan pada atribut `is_dipinjam` untuk membaca status peminjaman tanpa mengakses atribut private secara langsung. |

## Fitur Program

Program Sistem Manajemen Perpustakaan memiliki beberapa fitur, yaitu:

1. **Menambahkan Item:** Menambahkan buku dan majalah ke dalam koleksi perpustakaan.
2. **Menampilkan Katalog:** Menampilkan seluruh item beserta informasi dan status ketersediaannya.
3. **Menampilkan Item Tersedia:** Menampilkan item yang belum dipinjam.
4. **Mencari Berdasarkan ID:** Mencari item menggunakan ID yang telah terdaftar.
5. **Mencari Berdasarkan Judul:** Mencari item berdasarkan judul, termasuk pencarian sebagian kata.
6. **Peminjaman dan Pengembalian:** Mengubah status item menjadi dipinjam atau tersedia kembali.

## Struktur File

```text
ReginaCahyaniPuteri_124140063_P5/
│
├── library_item.py
├── library.py
├── main.py
├── README.md
│
└── screenshots/
    ├── katalog.png
    ├── pencarian.png
    └── peminjaman.png
```

**Keterangan:**

- `library_item.py`: Berisi abstract class `LibraryItem` beserta subclass `Book` dan `Magazine`.
- `library.py`: Berisi class `Library` untuk mengelola koleksi perpustakaan.
- `main.py`: Berisi program utama untuk menjalankan dan menguji seluruh fitur.
- `README.md`: Berisi dokumentasi program.
- `screenshots/`: Menyimpan bukti tangkapan layar hasil eksekusi program.

## Panduan Menjalankan Program

Pastikan Python sudah terinstal pada perangkat.

Langkah-langkah menjalankan program:

1. Buka folder proyek menggunakan Visual Studio Code.
2. Buka terminal pada folder proyek.
3. Jalankan perintah berikut:

```bash
py main.py
```

4. Program akan dijalankan dan menampilkan hasil pengelolaan perpustakaan melalui terminal.

## Screenshot Output

### 1. Penambahan Item dan Katalog Perpustakaan

Screenshot berikut menunjukkan proses penambahan buku dan majalah serta tampilan katalog perpustakaan.

![Penambahan Item dan Katalog](Gambar/katalog.png)

### 2. Pencarian Item

Screenshot berikut menunjukkan proses pencarian item berdasarkan ID dan judul.

![Pencarian Item](Gambar/pencarian.png)

### 3. Status Peminjaman dan Ketersediaan

Screenshot berikut menunjukkan perubahan status item ketika dipinjam dan dikembalikan serta daftar item yang tersedia.

![Status Peminjaman](Gambar/daftar.png)

## Kesimpulan

Melalui program ini, konsep Object-Oriented Programming (OOP) dalam Python diterapkan untuk membangun sistem manajemen perpustakaan sederhana. Penggunaan class, inheritance, encapsulation, polymorphism, dan abstraction membantu membuat program lebih terstruktur, terorganisasi, dan mudah dikembangkan.
