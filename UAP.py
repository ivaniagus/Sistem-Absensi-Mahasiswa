import datetime
import json
import os

absensi = {}

try:
    with open('absensi_data.json','r') as f:
        absensi = json.load(f)
except:
    absensi = {}

def simpan_data():
    with open('absensi_data.json','w') as f:
        json.dump(absensi,f,indent=4)

def tambah_absen():
    print("Absen")
    kelas = input("Masukkan nama grup/kelas: ").lower()

    if kelas not in absensi:
        absensi[kelas] = {"tanggal": [], "data": {}}

    print("1. Input manual\n2. Input dari file .txt")
    pilih = input("Pilih metode input: ")

    siswa = []
    if pilih == "1":
        print("Ketik nama siswa, ketik 'done' untuk selesai:")
        while True:
            nama = input("Nama: ")
            if nama.lower() == 'done':
                break
            siswa.append(nama)
    elif pilih == "2":
        path = input("Masukkan path lengkap file txt: ")
        if not os.path.isfile(path):
            print("File tidak ditemukan di path tersebut!")
            return
        try:
            with open(path, 'r', encoding='utf-8') as f:
                siswa = [line.strip() for line in f if line.strip()]
        except Exception as e:
            print("File tidak dapat dibaca!", e)
            return
    else:
        print("Pilihan tidak valid!")
        return

    if not siswa:
        print("Daftar siswa kosong!")
        return

    today = str(datetime.date.today())
    absensi[kelas]["tanggal"].append(today)
    absensi[kelas]["data"][today] = []

    print("\nDaftar siswa:")
    for i in siswa:
        print("-", i)

    hadir_semua = input("Hadir semua? (y/n): ").lower()

    if hadir_semua == 'y':
        for i in siswa:
            absensi[kelas]["data"][today].append({"nama": i, "ket": "hadir"})
    else:
        tidak_hadir = []
        print("Masukkan siswa yang tidak hadir (ketik 'done' untuk selesai)")
        while True:
            nama = input("Nama: ")
            if nama.lower() == 'done':
                break
            if nama not in siswa:
                print("Nama tidak ada di daftar!")
                continue
            ket = input("Keterangan (izin/sakit/dispen): ").lower()
            tidak_hadir.append({"nama": nama, "ket": ket})

        for i in siswa:
            record = next((x for x in tidak_hadir if x["nama"] == i), None)
            if record:
                absensi[kelas]["data"][today].append(record)
            else:
                absensi[kelas]["data"][today].append({"nama": i, "ket": "hadir"})

    print("Absensi berhasil dibuat untuk", kelas)
    simpan_data()

def lihat_grup():
    print("List Absensi")
    if not absensi:
        print("Belum ada list absensi.")
        return
    for g in absensi:
        print("-", g)

def lihat_absensi_pergrup():
    print("Lihat Absensi Pergrub")
    grup = input("Masukkan nama: ").lower()
    
    if grup not in absensi:
        print("tidak ditemukan!")
        return

    print(f"Tanggal absensi untuk {grup}:")
    for t in absensi[grup]["tanggal"]:
        print("-", t)

    tgl = input("Pilih tanggal: ")
    if tgl not in absensi[grup]["data"]:
        print("Tanggal tidak ditemukan!")
        return

    print(f"Absensi {grup} - {tgl}:")
    for d in absensi[grup]["data"][tgl]:
        print(f"{d['nama']} - {d['ket']}")

    return
    for i in absensi:
        print("-", i)

def edit_absen():
    print("Edit Absensi")
    kelas = input("Masukkan nama: ").lower()

    if kelas not in absensi:
        print("tidak ditemukan!")
        return

    print("Tanggal absensi:")
    for idx, tgl in enumerate(absensi[kelas]["tanggal"], 1):
        print(f"{idx}. {tgl}")

    pilih = int(input("Pilih tanggal: ")) - 1
    tanggal = absensi[kelas]["tanggal"][pilih]

    data = absensi[kelas]["data"][tanggal]

    print("Data absensi:")
    for i, d in enumerate(data, 1):
        print(f"{i}. {d['nama']} - {d['ket']}")

    idx = int(input("Pilih nomor yang ingin diedit: ")) - 1
    baru = input("Masukkan keterangan (hadir/izin/sakit/dispen): ")
    data[idx]['ket'] = baru

    print("Data berhasil diubah!")

def rekap_mingguan():
    print("Rekap Absensi")
    kelas = input("Masukkan nama: ").lower()

    if kelas not in absensi:
        print("tidak ditemukan!")
        return

    tanggal_list = absensi[kelas]["tanggal"]
    data_kelas = absensi[kelas]["data"]

    semua_siswa = set()
    for tgl in tanggal_list:
        for d in data_kelas[tgl]:
            semua_siswa.add(d['nama'])

    print(f"Absensi Kelas {kelas}")

    for siswa in sorted(semua_siswa):
        print(f"{siswa}")
        hadir = izin = sakit = dispen = 0

        for tgl in tanggal_list:
            data = next((d for d in data_kelas[tgl] if d['nama'] == siswa), None)
            if data:
                if data['ket'] == 'hadir': hadir += 1
                elif data['ket'] == 'izin': izin += 1
                elif data['ket'] == 'sakit': sakit += 1
                elif data['ket'] == 'dispen': dispen += 1

        print(f"    hadir = {hadir}")
        print(f"    sakit = {sakit}")
        print(f"    izin = {izin}")
        print(f"    dispen = {dispen}")

    return

    tanggal_list = absensi[kelas]["tanggal"]
    data_kelas = absensi[kelas]["data"]

    for tgl in tanggal_list:
        print(f"Rekap Tanggal {tgl}")
        data = data_kelas[tgl]

        siswa = sorted({d['nama'] for d in data})

        total_hadir = sum(1 for d in data if d['ket'] == 'hadir')
        total_izin = sum(1 for d in data if d['ket'] == 'izin')
        total_sakit = sum(1 for d in data if d['ket'] == 'sakit')
        total_dispen = sum(1 for d in data if d['ket'] == 'dispen')

        for s in siswa:
            ket = next((d['ket'] for d in data if d['nama']==s), '-')
            print(f"{s} : {ket}")

        print(f"Total: hadir={total_hadir}, izin={total_izin}, sakit={total_sakit}, dispen={total_dispen}")

    return

    tanggal_list = absensi[kelas]["tanggal"]
    data_kelas = absensi[kelas]["data"]

    semua_siswa = set()
    for tgl in tanggal_list:
        for d in data_kelas[tgl]:
            semua_siswa.add(d["nama"])

    print(f"Rekap {kelas}:")
    print("Tanggal:")
    for t in tanggal_list:
        print(f"- {t}")

    print("Rekap Siswa")
    for siswa in sorted(semua_siswa):
        print(f"{siswa}:")
        for tgl in tanggal_list:
            data_tgl = next((d for d in data_kelas[tgl] if d['nama'] == siswa), None)
            if data_tgl:
                print(f"  {tgl}: {data_tgl['ket']}")
            else:
                print(f"  {tgl}: -")

    return

    print("Masukkan rentang minggu:")
    tgl_mulai = input("Tanggal mulai (YYYY-MM-DD): ")
    tgl_akhir = input("Tanggal akhir (YYYY-MM-DD): ")

    laporan = {}
    for tgl, data in absensi[kelas]['data'].items():
        if tgl_mulai <= tgl <= tgl_akhir:
            for d in data:
                nama = d['nama']
                ket = d['ket']
                if nama not in laporan:
                    laporan[nama] = {"hadir":0, "izin":0, "sakit":0, "dispen":0}
                laporan[nama][ket] += 1

    print(f"Rekap {kelas} ({tgl_mulai} s/d {tgl_akhir}):")
    for nama, stat in laporan.items():
        print(f"- {nama}: hadir {stat['hadir']}, izin {stat['izin']}, sakit {stat['sakit']}, dispen {stat['dispen']}")

    print("Rekap Mingguan")
    kelas = input("Masukkan nama: ").lower()

    if kelas not in absensi:
        print("tidak ditemukan!")
        return

    for tgl, data in absensi[kelas]['data'].items():
        print(f"Tanggal {tgl}:")
        hadir = sum(1 for x in data if x['ket'] == 'hadir')
        total = len(data)
        print(f"  Hadir: {hadir}/{total}")

def cetak_absen():
    print("Cetak Absensi")
    kelas = input("Masukkan nama: ").lower()

    if kelas not in absensi:
        print("tidak ditemukan!")
        return

    print("Tanggal tersedia:")
    tanggal_list = absensi[kelas]['tanggal']

    for i, tgl in enumerate(tanggal_list, 1):
        print(f"{i}. {tgl}")

    pilih = int(input("Pilih tanggal: ")) - 1
    tanggal = tanggal_list[pilih]
    data = absensi[kelas]['data'][tanggal]

    filename = f"absen_{kelas}_{tanggal}.txt"

    with open(filename, 'w') as f:
        f.write(f"Absensi Kelas {kelas} - {tanggal}\n\n")
        for d in data:
            f.write(f"{d['nama']} - {d['ket']}\n")

    print("File berhasil dicetak sebagai:", filename)

def hapus_grup():
    print("Hapus List Absen")
    kelas = input("Masukkan list yang ingin dihapus: ").lower()

    if kelas not in absensi:
        print("tidak ditemukan!")
        return

    konfirm = input(f"Yakin hapus grup '{kelas}'? (y/n): ").lower()
    if konfirm == 'y':
        del absensi[kelas]
        print("berhasil dihapus.")
    else:
        print("Dibatalkan.")

def menu():
    while True:
        print("\n Menu Program Absen Kelas SI")
        print("1. Tambah Absen")
        print("2. Lihat List Absen")
        print("3. Edit Absensi")
        print("4. List Absen")
        print("5. Rekap")
        print("6. Cetak Absen")
        print("7. Hapus Grup Absensi")
        print("8. Keluar")

        pilih = input("Pilih menu: ")

        if pilih == "1": tambah_absen()
        elif pilih == "2": lihat_grup()
        elif pilih == "3": edit_absen()
        elif pilih == "4": lihat_absensi_pergrup()
        elif pilih == "5": rekap_mingguan()
        elif pilih == "6": cetak_absen()
        elif pilih == "7": hapus_grup()
        elif pilih == "8": simpan_data(); break
        else: print("Pilihan tidak valid!")

menu()
