
from abc import ABC, abstractmethod


class LibraryItem(ABC):
    """
    Abstract class yang menjadi dasar untuk semua item perpustakaan.
    """

    def __init__(self, item_id, judul, tahun_terbit):
        # Protected attribute
        self._item_id = item_id
        self._judul = judul
        self._tahun_terbit = tahun_terbit

        # Private attribute
        self.__is_dipinjam = False

    @property
    def is_dipinjam(self):
        """Mengembalikan status peminjaman item."""
        return self.__is_dipinjam

    def pinjam(self):
        """Mengubah status item menjadi sedang dipinjam."""
        if not self.__is_dipinjam:
            self.__is_dipinjam = True
            return True
        return False

    def kembalikan(self):
        """Mengubah status item menjadi tersedia."""
        if self.__is_dipinjam:
            self.__is_dipinjam = False
            return True
        return False

    @abstractmethod
    def get_detail(self):
        """Menampilkan detail informasi item."""
        pass


class Book(LibraryItem):
    """
    Class Book untuk merepresentasikan buku perpustakaan.
    """

    def __init__(self, item_id, judul, tahun_terbit, penulis, penerbit):
        super().__init__(item_id, judul, tahun_terbit)
        self.penulis = penulis
        self.penerbit = penerbit

    def get_detail(self):
        """Mengembalikan informasi lengkap buku."""
        return (
            f"[BUKU] ID: {self._item_id} | "
            f"Judul: {self._judul} | "
            f"Tahun: {self._tahun_terbit} | "
            f"Penulis: {self.penulis} | "
            f"Penerbit: {self.penerbit}"
        )


class Magazine(LibraryItem):
    """
    Class Magazine untuk merepresentasikan majalah perpustakaan.
    """

    def __init__(self, item_id, judul, tahun_terbit, edisi, kategori):
        super().__init__(item_id, judul, tahun_terbit)
        self.edisi = edisi
        self.kategori = kategori

    def get_detail(self):
        """Mengembalikan informasi lengkap majalah."""
        return (
            f"[MAJALAH] ID: {self._item_id} | "
            f"Judul: {self._judul} | "
            f"Tahun: {self._tahun_terbit} | "
            f"Edisi: {self.edisi} | "
            f"Kategori: {self.kategori}"
        )
