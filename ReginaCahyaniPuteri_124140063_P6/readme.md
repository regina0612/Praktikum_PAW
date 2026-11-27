# RESTful API Manajemen Mata Kuliah

## Identitas
- **Nama:** Regina Cahyani Puteri
- **NIM:** 124140063
- **Prodi:** Teknik Informatika
- **Kelas:** RA

## Deskripsi
Aplikasi RESTful API untuk mengelola data mata kuliah menggunakan Pyramid Framework dan PostgreSQL dengan operasi CRUD.

## Teknologi
Python, Pyramid, PostgreSQL, SQLAlchemy, Alembic, dan cURL.

## Endpoint API

| Method | Endpoint | Fungsi |
|---|---|---|
| GET | `/api/matakuliah` | Menampilkan semua data |
| GET | `/api/matakuliah/{id}` | Detail data |
| POST | `/api/matakuliah` | Menambah data |
| PUT | `/api/matakuliah/{id}` | Mengubah data |
| DELETE | `/api/matakuliah/{id}` | Menghapus data |

Atribut: `id`, `kode_mk`, `nama_mk`, `sks`, dan `semester`.

## Pengujian
API diuji menggunakan cURL melalui CMD, meliputi seluruh operasi CRUD, validasi field wajib, dan penanganan data tidak ditemukan (404).

## Cara Menjalankan

1. Aktifkan virtual environment:
   ```cmd
   venv\Scripts\activate