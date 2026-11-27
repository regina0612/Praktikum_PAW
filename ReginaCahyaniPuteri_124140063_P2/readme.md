
# CampusMate – Personal Student Dashboard

## 1. Pengenalan

CampusMate merupakan aplikasi personal dashboard sederhana yang dikembangkan untuk membantu mahasiswa mengelola aktivitas akademik sehari-hari. Aplikasi ini dirancang agar mahasiswa dapat mencatat tugas, memantau perkembangan pengerjaan, serta mengatur prioritas tugas dalam satu halaman.

Proyek ini dibuat sebagai implementasi pembelajaran JavaScript Next Generation (ES6+) dengan menerapkan konsep pemrograman JavaScript dalam pengembangan aplikasi web interaktif.

## 2. Penjelasan Aplikasi

CampusMate memiliki beberapa fitur utama, yaitu:

- **Dashboard Greeting:** Menampilkan sapaan berdasarkan waktu dan tanggal saat ini.
- **Task Management:** Menambahkan, melihat, mengedit, dan menghapus tugas.
- **Task Status:** Mengubah status tugas menjadi selesai atau belum selesai.
- **Task Filter:** Menyaring tugas berdasarkan kategori All, Pending, dan Completed.
- **Task Statistics:** Menampilkan jumlah seluruh tugas, tugas selesai, dan tugas yang belum selesai.
- **Local Storage:** Menyimpan data tugas agar tidak hilang ketika halaman di-refresh.
- **Quote of the Day:** Menampilkan kutipan motivasi secara acak yang dapat diganti melalui tombol Refresh Quote.

### Teknologi yang Digunakan

- HTML5
- CSS3
- JavaScript ES6+
- Browser Local Storage

## 3. Keterhubungan Program dengan Materi Praktikum

Pengembangan CampusMate menerapkan beberapa konsep JavaScript ES6+ yang telah dipelajari selama praktikum.

| Materi Praktikum | Implementasi dalam CampusMate |
|---|---|
| Variables (let dan const) | Menyimpan data dan mengelola variabel aplikasi. |
| Arrow Functions | Membuat fungsi untuk mengelola dan menampilkan data. |
| Classes dan Objects | Menggunakan class `TaskItem` dan `DashboardApp`. |
| Constructor dan Methods | Menginisialisasi objek tugas dan mengelola operasi CRUD. |
| ES6 Modules | Memisahkan kode menggunakan `import` dan `export`. |
| Array Methods | Menggunakan `map()` dan `filter()` untuk mengolah daftar tugas. |
| Destructuring | Mengambil properti objek tugas. |
| Template Literals | Membuat tampilan HTML secara dinamis. |
| DOM Manipulation | Mengubah dan memperbarui elemen halaman. |
| Event Listeners | Menangani interaksi pengguna dengan aplikasi. |
| Local Storage | Menyimpan dan mengambil data tugas dari browser. |
| JSON | Menggunakan `JSON.stringify()` dan `JSON.parse()` untuk mengelola data. |

## 4. Struktur Folder

Berikut merupakan struktur folder proyek CampusMate:

```text
CampusMate/
├── index.html
├── css/
│   └── style.css
├── js/
│   ├── main.js
│   ├── TaskItem.js
│   └── DashboardApp.js
├── assets/
│   └── documentation/
│       ├── dashboard.png
│       ├── task-management.png
│       └── filter-storage.png
└── README.md
```

## 5. Dokumentasi Aplikasi

### 5.1 Tampilan Dashboard

Menampilkan halaman utama CampusMate yang berisi sapaan pengguna, tanggal, Quote of the Day, statistik tugas, dan daftar tugas.

![Dashboard CampusMate](Gambar/1.png)

### 5.2 Fitur Task Management

Menampilkan fitur untuk menambahkan, mengedit, menghapus, serta mengubah status tugas.

![Task Management](Gambar/2.png)

### 5.3 Fitur Task Filter dan Local Storage

Menampilkan fitur penyaringan tugas berdasarkan status serta penyimpanan data menggunakan Local Storage agar data tetap tersedia setelah halaman di-refresh.

![Task Filter dan Local Storage](Gambar/3.png)

## 6. Cara Menjalankan Aplikasi

1. Download atau clone repository CampusMate.
2. Buka folder proyek menggunakan Visual Studio Code.
3. Jalankan file `index.html` menggunakan Live Server.
4. Aplikasi CampusMate akan terbuka melalui browser dan siap digunakan.

## 7. Tujuan Pembelajaran

Proyek ini bertujuan untuk menerapkan konsep JavaScript ES6+ secara langsung dalam pengembangan aplikasi web, khususnya dalam pengelolaan data, manipulasi DOM, penggunaan modular JavaScript, serta penyimpanan data menggunakan Local Storage.
