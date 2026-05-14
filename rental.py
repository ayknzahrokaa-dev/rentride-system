from datetime import datetime


class Rental:
    def __init__(self, id_rental, pelanggan, kendaraan, lama_sewa):
        self.id_rental = id_rental
        self.pelanggan = pelanggan
        self.kendaraan = kendaraan
        self.tanggal_pinjam = datetime.now()
        self.lama_sewa = lama_sewa
        self.total_biaya = 0

    def proses_rental(self):
        if self.kendaraan.status == "Disewa":
            print("Kendaraan sedang tidak tersedia.")
            return

        self.kendaraan.ubah_status("Disewa")

        # polymorphism + subtyping
        self.total_biaya = self.kendaraan.hitung_biaya(
            self.lama_sewa
        )

        print("\n===== RENTAL BERHASIL =====")
        print(f"ID Rental      : {self.id_rental}")
        print(f"Pelanggan      : {self.pelanggan._nama}")
        print(f"Kendaraan      : {self.kendaraan.merk}")
        print(f"Lama Sewa      : {self.lama_sewa} hari")
        print(f"Total Biaya    : Rp {self.total_biaya}")

    def selesai_rental(self):
        self.kendaraan.ubah_status("Tersedia")
        print("Rental selesai.")

    def tampilkan_detail(self):
        print("\n===== DETAIL RENTAL =====")
        print(f"ID Rental   : {self.id_rental}")
        print(f"Pelanggan   : {self.pelanggan._nama}")
        print(f"Kendaraan   : {self.kendaraan.merk}")
        print(f"Status      : {self.kendaraan.status}")
        print(f"Total Bayar : Rp {self.total_biaya}")