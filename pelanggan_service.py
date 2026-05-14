from user import Pelanggan
from storage import daftar_pelanggan

class PelangganService:

    @staticmethod
    def tambah_pelanggan():

        id_user = input("ID Pelanggan : ")
        nama = input("Nama          : ")
        email = input("Email         : ")
        password = input("Password      : ")
        no_sim = input("No SIM        : ")
        no_hp = input("No HP         : ")

        pelanggan = Pelanggan(
            id_user,
            nama,
            email,
            password,
            no_sim,
            no_hp
        )

        daftar_pelanggan.append(pelanggan)

        print("Pelanggan berhasil ditambahkan.")

    @staticmethod
    def tampilkan_pelanggan():

        if not daftar_pelanggan:
            print("Belum ada pelanggan.")
            return

        print("\n===== DATA PELANGGAN =====")

        for pelanggan in daftar_pelanggan:

            pelanggan.tampilkan_info()

            print(f"No SIM : {pelanggan.no_sim}")
            print(f"No HP  : {pelanggan.no_hp}")

            print("-" * 30)

    @staticmethod
    def cari_pelanggan(id_user):

        for pelanggan in daftar_pelanggan:

            if pelanggan._id_user == id_user:
                return pelanggan

        return None

    @staticmethod
    def edit_pelanggan():

        id_user = input("Masukkan ID pelanggan: ")

        pelanggan = PelangganService.cari_pelanggan(id_user)

        if pelanggan:

            pelanggan._nama = input("Nama baru : ")
            pelanggan.no_hp = input("No HP baru: ")

            print("Data berhasil diubah.")

        else:
            print("Pelanggan tidak ditemukan.")

    @staticmethod
    def hapus_pelanggan():

        id_user = input("Masukkan ID pelanggan: ")

        pelanggan = PelangganService.cari_pelanggan(id_user)

        if pelanggan:
            daftar_pelanggan.remove(pelanggan)

            print("Pelanggan berhasil dihapus.")

        else:
            print("Pelanggan tidak ditemukan.")