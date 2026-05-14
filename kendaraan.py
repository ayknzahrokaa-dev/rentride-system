class Kendaraan:
    def __init__(self, id_kendaraan, merk, model, tahun, harga_sewa):
        self.id_kendaraan = id_kendaraan
        self.merk = merk
        self.model = model
        self.tahun = tahun
        self.harga_sewa = harga_sewa
        self.status = "Tersedia"

    def tampilkan_info(self):
        print(f"ID Kendaraan : {self.id_kendaraan}")
        print(f"Merk          : {self.merk}")
        print(f"Model         : {self.model}")
        print(f"Tahun         : {self.tahun}")
        print(f"Harga Sewa    : Rp {self.harga_sewa}")
        print(f"Status        : {self.status}")

    def ubah_status(self, status_baru):
        self.status = status_baru

    def hitung_biaya(self, hari):
        return self.harga_sewa * hari


class Mobil(Kendaraan):
    def __init__(self, id_kendaraan, merk, model, tahun,
                 harga_sewa, jumlah_kursi, transmisi):

        super().__init__(
            id_kendaraan,
            merk,
            model,
            tahun,
            harga_sewa
        )

        self.jumlah_kursi = jumlah_kursi
        self.transmisi = transmisi

    def hitung_biaya(self, hari):
        return self.harga_sewa * hari


class Motor(Kendaraan):
    def __init__(self, id_kendaraan, merk, model, tahun,
                 harga_sewa, cc_motor, tipe_motor):

        super().__init__(
            id_kendaraan,
            merk,
            model,
            tahun,
            harga_sewa
        )

        self.cc_motor = cc_motor
        self.tipe_motor = tipe_motor

    def hitung_biaya(self, hari):
        diskon = 0.05
        total = self.harga_sewa * hari
        return total - (total * diskon)


class Bus(Kendaraan):
    def __init__(self, id_kendaraan, merk, model, tahun,
                 harga_sewa, kapasitas_penumpang):

        super().__init__(
            id_kendaraan,
            merk,
            model,
            tahun,
            harga_sewa
        )

        self.kapasitas_penumpang = kapasitas_penumpang

    def hitung_biaya(self, hari):
        tambahan_supir = 150000
        return (self.harga_sewa * hari) + tambahan_supir