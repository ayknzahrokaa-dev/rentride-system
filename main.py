from pelanggan_service import (
    PelangganService
)

from kendaraan_service import (
    KendaraanService
)

from rental_service import (
    RentalService
)

from laporan import Laporan
from user import Admin, Pelanggan
from kendaraan import Mobil, Motor, Bus

from storage import (
    daftar_pelanggan,
    daftar_kendaraan
)

# =========================
# DATA ADMIN
# =========================

admin = Admin(
    "ADM01",
    "Azra",
    "ayik@gmail.com",
    "admin123",
    "Manager",
    "082247497172"
)

# =========================
# DATA AWAL PELANGGAN
# =========================

pelanggan1 = Pelanggan(
    "PLG01",
    "Budi",
    "budi@gmail.com",
    "123",
    "SIM001",
    "081234567890"
)

pelanggan2 = Pelanggan(
    "PLG02",
    "Andi",
    "andi@gmail.com",
    "123",
    "SIM002",
    "089876543210"
)

daftar_pelanggan.append(pelanggan1)
daftar_pelanggan.append(pelanggan2)

# =========================
# DATA AWAL KENDARAAN
# =========================

mobil1 = Mobil(
    "BM 0190 L",
    "Toyota",
    "Avanza",
    2023,
    500000,
    7,
    "Automatic"
)

motor1 = Motor(
    "BM 8017 K",
    "Honda",
    "Vario",
    2022,
    150000,
    160,
    "Matic"
)

bus1 = Bus(
    "BM 0111 KA",
    "Mercedes",
    "OH 1526",
    2020,
    2000000,
    40
)

daftar_kendaraan.append(mobil1)
daftar_kendaraan.append(motor1)
daftar_kendaraan.append(bus1)

# =========================
# LOGIN ADMIN
# =========================

print("===== LOGIN ADMIN =====")

email = input("Masukkan Email    : ")
password = input("Masukkan Password : ")

if (
    email == admin._email and
    password == admin._password
):

    print("\nLogin berhasil.")
    admin.login()

else:
    print("\nEmail atau password salah.")
    exit()

# =========================
# MENU UTAMA
# =========================

while True:

    print("\n===== RENTRIDE SYSTEM =====")
    print("1. Kelola Pelanggan")
    print("2. Kelola Kendaraan")
    print("3. Rental Kendaraan")
    print("4. Pengembalian Kendaraan")
    print("5. Lihat Rental")
    print("6. Laporan")
    print("7. Keluar")

    pilihan = input("Pilih menu: ")

    # =========================
    # MENU PELANGGAN
    # =========================

    if pilihan == "1":

        while True:

            print("\n===== MENU PELANGGAN =====")
            print("1. Tambah Pelanggan")
            print("2. Lihat Pelanggan")
            print("3. Edit Pelanggan")
            print("4. Hapus Pelanggan")
            print("5. Kembali")

            pilih = input("Pilih menu: ")

            if pilih == "1":
                PelangganService.tambah_pelanggan()

            elif pilih == "2":
                PelangganService.tampilkan_pelanggan()

            elif pilih == "3":
                PelangganService.edit_pelanggan()

            elif pilih == "4":
                PelangganService.hapus_pelanggan()

            elif pilih == "5":
                break

            else:
                print("Menu tidak tersedia.")

    # =========================
    # MENU KENDARAAN
    # =========================

    elif pilihan == "2":

        while True:

            print("\n===== MENU KENDARAAN =====")
            print("1. Tambah Kendaraan")
            print("2. Lihat Kendaraan")
            print("3. Kembali")

            pilih = input("Pilih menu: ")

            if pilih == "1":
                KendaraanService.tambah_kendaraan()

            elif pilih == "2":
                KendaraanService.tampilkan_kendaraan()

            elif pilih == "3":
                break

            else:
                print("Menu tidak tersedia.")

    # =========================
    # RENTAL
    # =========================

    elif pilihan == "3":

        RentalService.rental_kendaraan()

    # =========================
    # PENGEMBALIAN
    # =========================

    elif pilihan == "4":

        RentalService.pengembalian_kendaraan()

    # =========================
    # LIHAT RENTAL
    # =========================

    elif pilihan == "5":

        RentalService.tampilkan_rental()
        input("\nTekan Enter untuk lanjut...")

    # =========================
    # LAPORAN
    # =========================

    elif pilihan == "6":

        Laporan.tampilkan_laporan()
        input("\nTekan Enter untuk lanjut...")

    # =========================
    # KELUAR
    # =========================

    elif pilihan == "7":

        print("Program selesai.")
        break

    else:
        print("Menu tidak tersedia.")