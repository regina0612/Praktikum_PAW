
from library_item import LibraryItem


class Library:
    """
    Class Library untuk mengelola koleksi item perpustakaan.
    """

    def __init__(self, nama_perpustakaan):
        self.nama_perpustakaan = nama_perpustakaan

        # Private attribute untuk menyimpan koleksi item
        self.__koleksi = []

    def tambah_item(self, item):
        """
        Menambahkan item baru ke dalam koleksi perpustakaan.
        """
        if not isinstance(item, LibraryItem):
            print("Gagal! Item harus berupa Book atau Magazine.")
            return

        # Memeriksa apakah ID sudah digunakan
        for koleksi in self.__koleksi:
            if koleksi._item_id == item._item_id:
                print(f"Gagal! ID {item._item_id} sudah digunakan.")
                return

        self.__koleksi.append(item)
        print(f"Item '{item._judul}' berhasil ditambahkan.")

    def tampilkan_katalog(self):
        """
        Menampilkan seluruh item dalam koleksi perpustakaan.
        """
        print(f"\nKATALOG {self.nama_perpustakaan.upper()}")

        if not self.__koleksi:
            print("Belum ada item di perpustakaan.")
            return

        for item in self.__koleksi:
            status = "Dipinjam" if item.is_dipinjam else "Tersedia"

            # Polymorphism: memanggil get_detail()
            print(item.get_detail())
            print(f"Status: {status}")

    def tampilkan_item_tersedia(self):
        """
        Menampilkan seluruh item yang belum dipinjam.
        """
        print("\nDAFTAR ITEM TERSEDIA ")

        item_tersedia = [
            item for item in self.__koleksi
            if not item.is_dipinjam
        ]

        if not item_tersedia:
            print("Tidak ada item yang tersedia.")
            return

        for item in item_tersedia:
            print(item.get_detail())

    def cari_berdasarkan_id(self, item_id):
        """
        Mencari item berdasarkan ID.
        """
        for item in self.__koleksi:
            if item._item_id.lower() == item_id.lower():
                print("\nHASIL PENCARIAN ID")
                print(item.get_detail())
                print(
                    "Status:",
                    "Dipinjam" if item.is_dipinjam else "Tersedia"
                )
                return item

        print(f"Item dengan ID '{item_id}' tidak ditemukan.")
        return None

    def cari_berdasarkan_judul(self, judul):
        """
        Mencari item berdasarkan judul.
        """
        hasil = [
            item for item in self.__koleksi
            if judul.lower() in item._judul.lower()
        ]

        print("\nHASIL PENCARIAN JUDUL")

        if not hasil:
            print(f"Item dengan judul '{judul}' tidak ditemukan.")
            return []

        for item in hasil:
            print(item.get_detail())

        return hasil
