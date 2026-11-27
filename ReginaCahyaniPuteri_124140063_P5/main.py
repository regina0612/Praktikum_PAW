
from library_item import Book, Magazine
from library import Library


def main():
    """
    Fungsi utama untuk menjalankan sistem manajemen perpustakaan.
    """

    # 1. Membuat objek perpustakaan
    perpustakaan = Library("Perpustakaan Cerdas")

    # 2. Membuat beberapa objek buku
    buku1 = Book(
        "B001",
        "Belajar Python untuk Pemula",
        2023,
        "Andi Pratama",
        "Informatika"
    )

    buku2 = Book(
        "B002",
        "Dasar Pemrograman Python",
        2024,
        "Budi Santoso",
        "Elex Media"
    )

    buku3 = Book(
        "B003",
        "Pemrograman Berorientasi Objek",
        2022,
        "Rina Amelia",
        "Gramedia"
    )

    # 3. Membuat beberapa objek majalah
    majalah1 = Magazine(
        "M001",
        "Teknologi Masa Kini",
        2024,
        "Edisi 15",
        "Teknologi"
    )

    majalah2 = Magazine(
        "M002",
        "Dunia Sains",
        2023,
        "Edisi 10",
        "Pendidikan"
    )

    # 4. Menambahkan item ke perpustakaan
    print("MENAMBAHKAN ITEM")

    perpustakaan.tambah_item(buku1)
    perpustakaan.tambah_item(buku2)
    perpustakaan.tambah_item(buku3)
    perpustakaan.tambah_item(majalah1)
    perpustakaan.tambah_item(majalah2)

    # 5. Menampilkan seluruh katalog
    perpustakaan.tampilkan_katalog()

    # 6. Menguji pencarian berdasarkan ID
    print("\nMENCARI ITEM BERDASARKAN ID")
    perpustakaan.cari_berdasarkan_id("B001")

    # 7. Menguji pencarian berdasarkan judul
    print("\nMENCARI ITEM BERDASARKAN JUDUL")
    perpustakaan.cari_berdasarkan_judul("Python")

    # 8. Menguji peminjaman dan pengembalian
    print("\nPENGUJIAN STATUS PEMINJAMAN")

    print("Status awal buku:", buku1.is_dipinjam)

    buku1.pinjam()
    print("Status setelah dipinjam:", buku1.is_dipinjam)

    # Menampilkan katalog setelah peminjaman
    perpustakaan.tampilkan_katalog()

    # 9. Menguji daftar item yang tersedia
    perpustakaan.tampilkan_item_tersedia()

    # 10. Mengembalikan buku
    print("\nPENGEMBALIAN BUKU")

    buku1.kembalikan()
    print("Status setelah dikembalikan:", buku1.is_dipinjam)

    # Menampilkan katalog akhir
    perpustakaan.tampilkan_katalog()


if __name__ == "__main__":
    main()
