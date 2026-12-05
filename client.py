import requests

URL = "http://127.0.0.1:5000/mahasiswa"


def tampilkan(m):
    print(f"ID: {m['id']} | Nama: {m['nama']} | NIM: {m['nim']} | Jurusan: {m['jurusan']}")


def ambil_semua():
    respons = requests.get(URL, timeout=10)
    if respons.status_code == 200:
        for m in respons.json():
            tampilkan(m)
    else:
        print("Gagal mengambil data")


def ambil_satu(id):
    respons = requests.get(f"{URL}/{id}", timeout=10)
    if respons.status_code == 200:
        tampilkan(respons.json())
    elif respons.status_code == 404:
        print("Data tidak ditemukan")
    else:
        print("Gagal mengambil data")


def tambah():
    data = {
        "nama": input("Nama    : "),
        "nim": input("NIM     : "),
        "jurusan": input("Jurusan : "),
    }
    respons = requests.post(URL, json=data, timeout=10)
    if respons.status_code == 201:
        print("Data berhasil ditambahkan")
        tampilkan(respons.json())
    elif respons.status_code == 400:
        print(respons.json()["pesan"])
    else:
        print("Gagal menambah data")


def hapus(id):
    respons = requests.delete(f"{URL}/{id}", timeout=10)
    if respons.status_code == 200:
        print(respons.json()["pesan"])
    elif respons.status_code == 404:
        print("Data tidak ditemukan")
    else:
        print("Gagal menghapus data")


while True:
    print("\n=== Menu Mahasiswa ===")
    print("1. Lihat semua mahasiswa")
    print("2. Cari mahasiswa berdasarkan id")
    print("3. Tambah mahasiswa")
    print("4. Hapus mahasiswa")
    print("5. Keluar")
    pilihan = input("Pilih menu: ")

    try:
        if pilihan == "1":
            ambil_semua()
        elif pilihan == "2":
            ambil_satu(input("Masukkan id: "))
        elif pilihan == "3":
            tambah()
        elif pilihan == "4":
            hapus(input("Masukkan id: "))
        elif pilihan == "5":
            break
        else:
            print("Pilihan tidak valid")
    except requests.exceptions.RequestException:
        print("Error: server API belum berjalan atau tidak merespons")