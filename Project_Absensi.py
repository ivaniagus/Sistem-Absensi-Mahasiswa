absensi = []

def tambah_absen():
    print("=== Tambah Absensi ===")
    nama = input("Masukkan Nama Mahasiswa: ")
    ket = input("Keterangan (hadir/izin/sakit/dispen): ").lower()
    if ket not in["hadir", "izin", "sakit", "dispen"]:
        print("Keterangan tidak valid!")
        return
    absensi.append({
        "nama": nama,
        "ket": ket
    })
    print("Data absen berhasil ditambahkan!")

def lihat_absen():
    print("=== Daftar Absensi ===")
    if not absensi:
        print("Belum ada data absen.")
        return
    
    for i, data in enumerate(absensi, 1):
        print(f"{i}.{data["nama"]}-{data["ket"]}")

def cari_absen():
    print("=== Cari Absensi ===")
    nama = input("Masukkan nama nama yang ingin dicari: ")

    hasil = [i for i in absensi if i["nama"].lower() == nama.lower()]
    
    if hasil:
        print("Ditemukan: ")
        for i in hasil:
            print(f"-{i["nama"]} ({i["ket"]})")
    else:
        print("Mahasiswa tidak ditemukan!")
    print()

def hitung_persentase():
    print("=== Persentase Absensi ===")
    nama = input("Masukkan nama mahasiswa: ")

    data_mahasiswa = [i["ket"] for i in absensi if i["nama"].lower() == nama.lower()]
    
    if not data_mahasiswa:
        print("Mahasiswa tidak ditemukan")
        return
    
    total = len(data_mahasiswa)
    hadir = data_mahasiswa.count("hadir")

    persen = (hadir / total) * 100
    print(f"Kehadiran {nama}: {persen:.2f}%")

def menu():
    while True:
        print("=== Menu Absensi ===")
        print("1. Tambah Absen")
        print("2. Lihat Daftar Absensi")
        print("3. Cari Mahasiswa")
        print("4. Persentase Kehadiran")
        print("5. Keluar")

        pilihan = input("Pilih menu (1-5): ")

        if pilihan == "1":
            tambah_absen()
        elif pilihan == "2":
            lihat_absen()
        elif pilihan == "3":
            cari_absen()
        elif pilihan == "4":
            hitung_persentase()
        elif pilihan == "5":
            print("Terima kasih telah menggunakan absensi kami :>")
            break
        else:
            print("Pilihan tidak valid")
    menu()