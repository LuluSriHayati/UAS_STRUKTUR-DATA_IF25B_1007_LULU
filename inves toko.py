import csv
import os

FILE_CSV = "data_produk.csv"

# STACK untuk Undo Delete
riwayat_hapus = []


# =========================
# MEMBUAT FILE CSV
# =========================
def buat_file():

    if not os.path.exists(FILE_CSV):

        with open(FILE_CSV, mode="w", newline="") as file:

            writer = csv.writer(file)

            writer.writerow([
                "id",
                "nama",
                "stok",
                "harga"
            ])


# =========================
# LOAD DATA DARI CSV
# =========================
def load_data():

    data = {}

    with open(FILE_CSV, mode="r") as file:

        reader = csv.DictReader(file)

        for row in reader:

            data[row["id"]] = {
                "id": row["id"],
                "nama": row["nama"],
                "stok": int(row["stok"]),
                "harga": int(row["harga"])
            }

    return data


# =========================
# SIMPAN DATA KE CSV
# =========================
def save_data(data):

    with open(FILE_CSV, mode="w", newline="") as file:

        fieldnames = [
            "id",
            "nama",
            "stok",
            "harga"
        ]

        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames
        )

        writer.writeheader()

        for item in data.values():

            writer.writerow(item)


# =========================
# CREATE
# =========================
def tambah_produk(data):

    print("\n=== TAMBAH PRODUK ===")

    kode = input("ID Produk : ")

    if kode in data:

        print("ID sudah ada!")
        return

    nama = input("Nama Produk : ")

    try:

        stok = int(
            input("Stok Produk : ")
        )

        harga = int(
            input("Harga Produk : ")
        )

    except ValueError:

        print("Stok dan harga harus angka!")
        return

    data[kode] = {
        "id": kode,
        "nama": nama,
        "stok": stok,
        "harga": harga
    }

    save_data(data)

    print("Produk berhasil ditambah.")


# =========================
# READ
# =========================
def tampilkan_produk(data):

    print("\n")
    print("=" * 60)
    print("DATA PRODUK")
    print("=" * 60)

    print(
        f"{'ID':<10}"
        f"{'Nama':<20}"
        f"{'Stok':<10}"
        f"{'Harga':<10}"
    )

    print("-" * 60)

    if len(data) == 0:
        print("Data kosong")
        return

    for item in data.values():

        print(
            f"{item['id']:<10}"
            f"{item['nama']:<20}"
            f"{item['stok']:<10}"
            f"{item['harga']:<10}"
        )


# =========================
# UPDATE
# =========================
def update_produk(data):

    print("\n=== UPDATE PRODUK ===")

    kode = input("Masukkan ID : ")

    if kode not in data:

        print("Produk tidak ditemukan")
        return

    print("\nData Lama:")
    print(data[kode])

    nama = input("Nama Baru : ")

    try:

        stok = int(
            input("Stok Baru : ")
        )

        harga = int(
            input("Harga Baru : ")
        )

    except ValueError:

        print("Input harus angka")
        return

    data[kode]["nama"] = nama
    data[kode]["stok"] = stok
    data[kode]["harga"] = harga

    save_data(data)

    print("Update berhasil")


# =========================
# DELETE
# =========================
def hapus_produk(data):

    print("\n=== HAPUS PRODUK ===")

    kode = input("ID Produk : ")

    if kode not in data:

        print("Produk tidak ditemukan")
        return

    riwayat_hapus.append(
        data[kode]
    )

    del data[kode]

    save_data(data)

    print("Produk berhasil dihapus")


# =========================
# UNDO DELETE
# =========================
def undo_delete(data):

    print("\n=== UNDO DELETE ===")

    if len(riwayat_hapus) == 0:

        print("Tidak ada data pada stack")
        return

    produk = riwayat_hapus.pop()

    data[produk["id"]] = produk

    save_data(data)

    print("Data berhasil dikembalikan")


# =========================
# SEARCH ID
# =========================
def cari_id(data):

    print("\n=== CARI BERDASARKAN ID ===")

    keyword = input("Masukkan ID : ")

    ditemukan = False

    for item in data.values():

        if item["id"].lower() == keyword.lower():

            print("\nData Ditemukan")
            print("-" * 40)

            print("ID    :", item["id"])
            print("Nama  :", item["nama"])
            print("Stok  :", item["stok"])
            print("Harga :", item["harga"])

            ditemukan = True
            break

    if not ditemukan:
        print("Data tidak ditemukan")


# =========================
# SEARCH NAMA
# =========================
def cari_nama(data):

    print("\n=== CARI BERDASARKAN NAMA ===")

    keyword = input("Masukkan Nama : ")

    ditemukan = False

    print("-" * 60)

    for item in data.values():

        if keyword.lower() in item["nama"].lower():

            print(
                f"{item['id']:<10}"
                f"{item['nama']:<20}"
                f"{item['stok']:<10}"
                f"{item['harga']:<10}"
            )

            ditemukan = True

    if not ditemukan:
        print("Data tidak ditemukan")


# =========================
# MENU SEARCH
# =========================
def menu_search(data):

    while True:

        print("\n=== MENU SEARCH ===")
        print("1. Cari ID")
        print("2. Cari Nama")
        print("0. Kembali")

        pilih = input("Pilih : ")

        if pilih == "1":
            cari_id(data)

        elif pilih == "2":
            cari_nama(data)

        elif pilih == "0":
            break

        else:
            print("Pilihan tidak valid")


# =========================
# SORT HARGA
# =========================
def sorting_harga(data):

    hasil = sorted(
        data.values(),
        key=lambda x: x["harga"]
    )

    print("\n=== SORTING HARGA ===")

    for item in hasil:

        print(
            item["id"],
            item["nama"],
            item["stok"],
            item["harga"]
        )


# =========================
# SORT STOK
# =========================
def sorting_stok(data):

    hasil = sorted(
        data.values(),
        key=lambda x: x["stok"],
        reverse=True
    )

    print("\n=== SORTING STOK ===")

    for item in hasil:

        print(
            item["id"],
            item["nama"],
            item["stok"],
            item["harga"]
        )


# =========================
# SORT NAMA
# =========================
def sorting_nama(data):

    hasil = sorted(
        data.values(),
        key=lambda x: x["nama"].lower()
    )

    print("\n=== SORTING NAMA ===")

    for item in hasil:

        print(
            item["id"],
            item["nama"],
            item["stok"],
            item["harga"]
        )


# =========================
# MENU SORTING
# =========================
def menu_sorting(data):

    while True:

        print("\n=== MENU SORTING ===")
        print("1. Urut Harga")
        print("2. Urut Stok")
        print("3. Urut Nama")
        print("0. Kembali")

        pilih = input("Pilih : ")

        if pilih == "1":
            sorting_harga(data)

        elif pilih == "2":
            sorting_stok(data)

        elif pilih == "3":
            sorting_nama(data)

        elif pilih == "0":
            break

        else:
            print("Pilihan tidak valid")


# =========================
# STATISTIK
# =========================
def statistik(data):

    jumlah_produk = len(data)

    total_stok = 0
    total_nilai = 0

    for item in data.values():

        total_stok += item["stok"]

        total_nilai += (
            item["stok"] *
            item["harga"]
        )

    print("\n=== STATISTIK INVENTORI ===")

    print("Jumlah Produk :", jumlah_produk)
    print("Total Stok    :", total_stok)
    print("Total Nilai   :", total_nilai)


# =========================
# LAPORAN STOK MENIPIS
# =========================
def laporan_stok_menipis(data):

    print("\n=== STOK MENIPIS ===")

    ditemukan = False

    for item in data.values():

        if item["stok"] < 5:

            print(
                item["id"],
                item["nama"],
                item["stok"],
                item["harga"]
            )

            ditemukan = True

    if not ditemukan:
        print("Tidak ada stok menipis")


# =========================
# MENU UTAMA
# =========================
def menu():

    buat_file()

    while True:

        data = load_data()

        print("\n")
        print("=" * 50)
        print("SISTEM MANAJEMEN INVENTORI TOKO")
        print("=" * 50)

        print("1. Tambah Produk")
        print("2. Tampilkan Produk")
        print("3. Update Produk")
        print("4. Hapus Produk")
        print("5. Searching")
        print("6. Sorting")
        print("7. Undo Delete")
        print("8. Statistik")
        print("9. Laporan Stok Menipis")
        print("0. Keluar")

        pilih = input("Pilih Menu : ")

        if pilih == "1":
            tambah_produk(data)

        elif pilih == "2":
            tampilkan_produk(data)

        elif pilih == "3":
            update_produk(data)

        elif pilih == "4":
            hapus_produk(data)

        elif pilih == "5":
            menu_search(data)

        elif pilih == "6":
            menu_sorting(data)

        elif pilih == "7":
            undo_delete(data)

        elif pilih == "8":
            statistik(data)

        elif pilih == "9":
            laporan_stok_menipis(data)

        elif pilih == "0":

            print("Program selesai")
            break

        else:
            print("Menu tidak tersedia")


# =========================
# PROGRAM UTAMA
# =========================
if __name__ == "__main__":
    menu()