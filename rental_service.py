from rental import Rental
from pembayaran import Pembayaran

from storage import (
    daftar_pelanggan,
    daftar_kendaraan,
    daftar_rental
)


class RentalService:

    @staticmethod
    def tampilkan_pelanggan():

        if not daftar_pelanggan:
            print("Belum ada pelanggan.")
            return

        print("\n===== DAFTAR PELANGGAN =====")

        for pelanggan in daftar_pelanggan:

            print(
                f"{pelanggan._id_user} - "
                f"{pelanggan._nama}"
            )

    @staticmethod
    def tampilkan_kendaraan():

        if not daftar_kendaraan:
            print("Belum ada kendaraan.")
            return

        print("\n===== DAFTAR KENDARAAN =====")

        for kendaraan in daftar_kendaraan:

            print(
                f"{kendaraan.id_kendaraan} - "
                f"{kendaraan.merk} - "
                f"{kendaraan.status}"
            )

    @staticmethod
    def cari_pelanggan(id_user):

        for pelanggan in daftar_pelanggan:

            if pelanggan._id_user == id_user:
                return pelanggan

        return None

    @staticmethod
    def cari_kendaraan(id_kendaraan):

        for kendaraan in daftar_kendaraan:

            if kendaraan.id_kendaraan == id_kendaraan:
                return kendaraan

        return None

    @staticmethod
    def rental_kendaraan():

        if not daftar_pelanggan:
            print("Data pelanggan kosong.")
            return

        if not daftar_kendaraan:
            print("Data kendaraan kosong.")
            return

        RentalService.tampilkan_pelanggan()

        id_user = input("\nPilih ID pelanggan: ")

        pelanggan = RentalService.cari_pelanggan(id_user)

        if not pelanggan:
            print("Pelanggan tidak ditemukan.")
            return

        RentalService.tampilkan_kendaraan()

        id_kendaraan = input(
            "\nPilih ID kendaraan: "
        )

        kendaraan = RentalService.cari_kendaraan(
            id_kendaraan
        )

        if not kendaraan:
            print("Kendaraan tidak ditemukan.")
            return

        if kendaraan.status == "Disewa":
            print("Kendaraan sedang disewa.")
            return

        lama_sewa = int(
            input("Masukkan lama sewa (hari): ")
        )

        id_rental = f"RNT{len(daftar_rental)+1}"

        rental = Rental(
            id_rental,
            pelanggan,
            kendaraan,
            lama_sewa
        )

        rental.proses_rental()

        print("===== METODE PEMBAYARAN =====")
        print("1. Transfer Bank")
        print("2. Cash")

        pilih_pembayaran = input(
            "Pilih metode pembayaran: "
        )

        if pilih_pembayaran == "1":
            metode = "Transfer Bank"

        elif pilih_pembayaran == "2":
            metode = "Cash"

        else:
            print("Metode pembayaran tidak valid.")
            return

        pembayaran = Pembayaran(
            metode,
            rental.total_biaya
        )

        pembayaran.bayar()

        daftar_rental.append(rental)

        print("Rental berhasil ditambahkan.")

    @staticmethod
    def tampilkan_rental():

        if not daftar_rental:
            print("Belum ada transaksi rental.")
            return

        print("\n===== DATA RENTAL =====")

        for rental in daftar_rental:

            rental.tampilkan_detail()

            print("-" * 30)

    @staticmethod
    def pengembalian_kendaraan():

        if not daftar_rental:
            print("Belum ada transaksi.")
            return

        RentalService.tampilkan_rental()

        id_rental = input(
            "Masukkan ID Rental: "
        )

        for rental in daftar_rental:

            if rental.id_rental == id_rental:

                rental.selesai_rental()

                print(
                    "Kendaraan berhasil dikembalikan."
                )

                return

        print("ID Rental tidak ditemukan.")