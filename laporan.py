from storage import (
    daftar_kendaraan,
    daftar_pelanggan,
    daftar_rental
)


class Laporan:

    @staticmethod
    def total_kendaraan():
        return len(daftar_kendaraan)

    @staticmethod
    def total_pelanggan():
        return len(daftar_pelanggan)

    @staticmethod
    def total_rental():
        return len(daftar_rental)

    @staticmethod
    def kendaraan_tersedia():

        total = 0

        for kendaraan in daftar_kendaraan:

            if kendaraan.status == "Tersedia":
                total += 1

        return total

    @staticmethod
    def kendaraan_disewa():

        total = 0

        for kendaraan in daftar_kendaraan:

            if kendaraan.status == "Disewa":
                total += 1

        return total

    @staticmethod
    def total_pendapatan():

        total = 0

        for rental in daftar_rental:
            total += rental.total_biaya

        return total

    @staticmethod
    def tampilkan_laporan():

        print("\n===== LAPORAN RENTRIDE =====")

        print(
            f"Total Kendaraan      : "
            f"{Laporan.total_kendaraan()}"
        )

        print(
            f"Total Pelanggan      : "
            f"{Laporan.total_pelanggan()}"
        )

        print(
            f"Total Rental         : "
            f"{Laporan.total_rental()}"
        )
        print(
            f"Kendaraan Tersedia   : "
            f"{Laporan.kendaraan_tersedia()}"
        )

        print(
            f"Kendaraan Disewa     : "
            f"{Laporan.kendaraan_disewa()}"
        )

        print(
            f"Total Pendapatan     : "
            f"Rp {Laporan.total_pendapatan()}"
        )