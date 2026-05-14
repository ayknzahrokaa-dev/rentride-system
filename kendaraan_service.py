from kendaraan import Mobil, Motor, Bus
from storage import daftar_kendaraan


class KendaraanService:

    @staticmethod
    def tambah_kendaraan():

        print("\n===== TAMBAH KENDARAAN =====")
        print("1. Mobil")
        print("2. Motor")
        print("3. Bus")

        pilihan = input("Pilih jenis kendaraan: ")

        id_kendaraan = input("ID Kendaraan : ")
        merk = input("Merk          : ")
        model = input("Model         : ")
        tahun = int(input("Tahun         : "))
        harga = int(input("Harga Sewa    : "))

        if pilihan == "1":

            kursi = int(input("Jumlah Kursi  : "))
            transmisi = input("Transmisi     : ")

            kendaraan = Mobil(
                id_kendaraan,
                merk,
                model,
                tahun,
                harga,
                kursi,
                transmisi
            )

        elif pilihan == "2":

            cc = int(input("CC Motor      : "))
            tipe = input("Tipe Motor    : ")

            kendaraan = Motor(
                id_kendaraan,
                merk,
                model,
                tahun,
                harga,
                cc,
                tipe
            )

        elif pilihan == "3":

            kapasitas = int(
                input("Kapasitas Penumpang : ")
            )

            kendaraan = Bus(
                id_kendaraan,
                merk,
                model,
                tahun,
                harga,
                kapasitas
            )

        else:
            print("Pilihan tidak valid.")
            return

        daftar_kendaraan.append(kendaraan)

        print("Kendaraan berhasil ditambahkan.")

    @staticmethod
    def tampilkan_kendaraan():

        if not daftar_kendaraan:
            print("Belum ada kendaraan.")
            return

        print("\n===== DATA KENDARAAN =====")

        for kendaraan in daftar_kendaraan:

            kendaraan.tampilkan_info()

            print("-" * 30)