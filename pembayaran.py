class Pembayaran:
    def __init__(self, metode, jumlah):
        self.metode = metode
        self.jumlah = jumlah
        self.status = "Belum Lunas"

    def bayar(self):
        self.status = "Lunas"

        print("\n===== PEMBAYARAN =====")
        print(f"Metode Pembayaran : {self.metode}")
        print(f"Jumlah Bayar      : Rp {self.jumlah}")
        print(f"Status            : {self.status}")

    def cetak_struk(self):
        print("\n===== STRUK PEMBAYARAN =====")
        print(f"Metode : {self.metode}")
        print(f"Jumlah : Rp {self.jumlah}")
        print(f"Status : {self.status}")