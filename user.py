class User:
    def __init__(self, id_user, nama, email, password):
        self._id_user = id_user
        self._nama = nama
        self._email = email
        self._password = password

    def login(self):
        print(f"{self._nama} berhasil login.")

    def logout(self):
        print(f"{self._nama} berhasil logout.")

    def tampilkan_info(self):
        print(f"ID User : {self._id_user}")
        print(f"Nama    : {self._nama}")
        print(f"Email   : {self._email}")

    def menu(self):
        print("Menu User")


class Admin(User):
    def __init__(self, id_user, nama, email, password, jabatan, no_hp):
        super().__init__(id_user, nama, email, password)
        self.jabatan = jabatan
        self.no_hp = no_hp

    def tambah_kendaraan(self):
        print("Admin menambahkan kendaraan.")

    def hapus_kendaraan(self):
        print("Admin menghapus kendaraan.")

    def lihat_laporan(self):
        print("Admin melihat laporan.")

    def menu(self):
        print("Menu Admin")


class Pelanggan(User):
    def __init__(self, id_user, nama, email, password, no_sim, no_hp):
        super().__init__(id_user, nama, email, password)
        self.no_sim = no_sim
        self.no_hp = no_hp

    def sewa_kendaraan(self):
        print("Pelanggan menyewa kendaraan.")

    def lihat_riwayat(self):
        print("Melihat riwayat rental.")

    def menu(self):
        print("Menu Pelanggan")