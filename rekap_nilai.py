# ============================================================
# PROGRAM REKAP NILAI KELAS
# Mata Kuliah: Dasar Pemrograman
# Semester: Ganjil 2026/2027
#
# Komponen nilai: Tugas, UTS, UAS
# Rumus: Rata-rata sederhana
# Batas kelulusan: 65
# ============================================================

NAMA_FILE = "data_nilai.txt"
BATAS_LULUS = 65


# PROMPT AI:
# Buat fungsi untuk meminta input nilai mahasiswa berupa
# angka 0 sampai 100. Gunakan validasi agar input yang salah
# tidak menyebabkan program berhenti.

def input_nilai(pesan):
    """ Meminta nilai dan memvalidasi masukan pengguna. Parameter: pesan (str): Pesan input yang ditampilkan. Return: float: Nilai valid antara 0 sampai 100. Prasyarat: pesan berupa string. Kasus batas: Input huruf, negatif, kosong, dan lebih dari 100 ditolak dan pengguna diminta mengulang. """
    while True:
        try:
            masukan = input(pesan).strip()
            nilai = float(masukan)

            if not 0 <= nilai <= 100:
                print("Nilai harus antara 0 sampai 100.")
                continue

            return nilai

        except ValueError:
            print("Input tidak valid. Masukkan angka.")


# PROMPT AI:
# Buat fungsi untuk menambahkan data mahasiswa ke list
# dictionary dengan validasi nama dan komponen nilai.

def tambah_mahasiswa(data):
    """ Menambahkan satu data mahasiswa. Parameter: data (list): Daftar data mahasiswa. Return: bool: True jika berhasil ditambahkan. Prasyarat: data harus berupa list. Kasus batas: Nama kosong atau mengandung pemisah | ditolak. """
    while True:
        nama = input("Nama mahasiswa: ").strip()

        if not nama:
            print("Nama tidak boleh kosong.")
        elif "|" in nama:
            print("Nama tidak boleh mengandung karakter |.")
        else:
            break

    tugas = input_nilai("Nilai tugas: ")
    uts = input_nilai("Nilai UTS: ")
    uas = input_nilai("Nilai UAS: ")

    mahasiswa = {
        "nama": nama,
        "tugas": tugas,
        "uts": uts,
        "uas": uas
    }

    data.append(mahasiswa)

    print("Data mahasiswa berhasil ditambahkan.")
    return True


# PROMPT AI:
# Buat fungsi untuk menghitung nilai akhir mahasiswa
# menggunakan rata-rata sederhana dari tiga komponen nilai.

def hitung_nilai_akhir(tugas, uts, uas):
    """ Menghitung nilai akhir mahasiswa. Parameter: tugas (float): Nilai tugas. uts (float): Nilai UTS. uas (float): Nilai UAS. Return: float: Nilai akhir mahasiswa. Prasyarat: Ketiga nilai berada pada rentang 0 sampai 100. Kasus batas: Semua nilai 0 menghasilkan 0. Semua nilai 100 menghasilkan 100. """
    return (tugas + uts + uas) / 3


# PROMPT AI:
# Buat fungsi untuk menentukan grade berdasarkan
# nilai akhir dengan rentang A, B, C, D, dan E.

def tentukan_grade(nilai):
    """ Menentukan grade mahasiswa. Parameter: nilai (float): Nilai akhir mahasiswa. Return: str: Grade A, B, C, D, atau E. Prasyarat: Nilai berada pada rentang 0 sampai 100. Kasus batas: Nilai tepat 85, 75, 65, dan 50 harus mendapatkan grade sesuai ketentuan. """
    if nilai >= 85:
        return "A"
    elif nilai >= 75:
        return "B"
    elif nilai >= 65:
        return "C"
    elif nilai >= 50:
        return "D"
    else:
        return "E"


# PROMPT AI:
# Buat fungsi untuk menentukan status kelulusan mahasiswa
# dengan nilai minimal kelulusan sebesar 65.

def tentukan_status(nilai):
    """ Menentukan status kelulusan mahasiswa. Parameter: nilai (float): Nilai akhir mahasiswa. Return: str: Lulus atau Tidak Lulus. Prasyarat: Nilai berada pada rentang 0 sampai 100. Kasus batas: Nilai tepat 65 dinyatakan Lulus. """
    if nilai >= BATAS_LULUS:
        return "Lulus"

    return "Tidak Lulus"


# PROMPT AI:
# Buat fungsi untuk menghitung rata-rata nilai akhir
# seluruh mahasiswa menggunakan list dictionary.

def hitung_rata_rata(data):
    """ Menghitung rata-rata nilai akhir kelas. Parameter: data (list): Daftar data mahasiswa. Return: float: Rata-rata nilai akhir. Prasyarat: Data berisi dictionary mahasiswa yang valid. Kasus batas: Data kosong menghasilkan nilai 0. """
    if not data:
        return 0

    total = 0

    for mahasiswa in data:
        total += hitung_nilai_akhir(
            mahasiswa["tugas"],
            mahasiswa["uts"],
            mahasiswa["uas"]
        )

    return total / len(data)


# PROMPT AI:
# Buat fungsi untuk mengurutkan ranking mahasiswa dari
# nilai tertinggi ke terendah. Mahasiswa dengan nilai
# sama mendapatkan ranking yang sama.

def tampilkan_ranking(data):
    """ Mengurutkan dan menampilkan ranking mahasiswa. Parameter: data (list): Daftar data mahasiswa. Return: list: Data mahasiswa yang sudah diurutkan. Prasyarat: Setiap data memiliki nama dan tiga komponen nilai. Kasus batas: Data kosong menghasilkan list kosong. Nilai sama memperoleh peringkat sama. """
    hasil = sorted(
        data,
        key=lambda m: hitung_nilai_akhir(
            m["tugas"], m["uts"], m["uas"]
        ),
        reverse=True
    )

    if not hasil:
        print("Belum ada data mahasiswa.")
        return hasil

    print("\n========== RANKING MAHASISWA ==========")

    ranking = 0
    nilai_sebelumnya = None

    for posisi, mahasiswa in enumerate(hasil, start=1):
        nilai = hitung_nilai_akhir(
            mahasiswa["tugas"],
            mahasiswa["uts"],
            mahasiswa["uas"]
        )

        if nilai != nilai_sebelumnya:
            ranking = posisi

        print(
            f"{ranking}. {mahasiswa['nama']} "
            f"- Nilai: {nilai:.2f}"
        )

        nilai_sebelumnya = nilai

    return hasil


# PROMPT AI:
# Buat fungsi untuk menampilkan data mahasiswa lengkap
# dengan nilai akhir, grade, dan status kelulusan.

def tampilkan_data(data):
    """ Menampilkan seluruh data mahasiswa. Parameter: data (list): Daftar data mahasiswa. Return: None. Prasyarat: Data memiliki struktur dictionary yang benar. Kasus batas: Jika data kosong, tampilkan pesan informasi. """
    if not data:
        print("Data mahasiswa masih kosong.")
        return

    print("\n========== DATA NILAI MAHASISWA ==========")

    for mahasiswa in data:
        nilai = hitung_nilai_akhir(
            mahasiswa["tugas"],
            mahasiswa["uts"],
            mahasiswa["uas"]
        )

        print(f"\nNama : {mahasiswa['nama']}")
        print(f"Nilai Tugas : {mahasiswa['tugas']}")
        print(f"Nilai UTS : {mahasiswa['uts']}")
        print(f"Nilai UAS : {mahasiswa['uas']}")
        print(f"Nilai Akhir : {nilai:.2f}")
        print(f"Grade : {tentukan_grade(nilai)}")
        print(f"Status : {tentukan_status(nilai)}")


# PROMPT AI:
# Buat fungsi untuk menampilkan daftar mahasiswa lulus
# dan tidak lulus berdasarkan nilai akhir minimal 65.

def daftar_kelulusan(data):
    """ Memisahkan mahasiswa lulus dan tidak lulus. Parameter: data (list): Daftar data mahasiswa. Return: tuple: Berisi list mahasiswa lulus dan tidak lulus. Prasyarat: Data mahasiswa memiliki nilai yang valid. Kasus batas: Data kosong menghasilkan dua list kosong. """
    lulus = []
    tidak_lulus = []

    for mahasiswa in data:
        nilai = hitung_nilai_akhir(
            mahasiswa["tugas"],
            mahasiswa["uts"],
            mahasiswa["uas"]
        )

        if tentukan_status(nilai) == "Lulus":
            lulus.append(mahasiswa)
        else:
            tidak_lulus.append(mahasiswa)

    print("\n========== DAFTAR KELULUSAN ==========")

    print("\nMahasiswa Lulus:")
    if lulus:
        for mahasiswa in lulus:
            print("-", mahasiswa["nama"])
    else:
        print("Tidak ada mahasiswa yang lulus.")

    print("\nMahasiswa Tidak Lulus:")
    if tidak_lulus:
        for mahasiswa in tidak_lulus:
            print("-", mahasiswa["nama"])
    else:
        print("Tidak ada mahasiswa yang tidak lulus.")

    return lulus, tidak_lulus


# PROMPT AI:
# Buat fungsi untuk menyimpan data mahasiswa ke file teks
# dengan format nama|tugas|uts|uas dan penanganan error.

def simpan_data(data, nama_file):
    """ Menyimpan data mahasiswa ke file teks. Parameter: data (list): Daftar data mahasiswa. nama_file (str): Nama file tujuan. Return: bool: True jika berhasil, False jika gagal. Prasyarat: Data memiliki format dictionary yang benar. Kasus batas: Data kosong dapat disimpan sebagai file kosong. Kesalahan file ditangani tanpa menghentikan program. """
    try:
        with open(nama_file, "w", encoding="utf-8") as file:
            for mahasiswa in data:
                file.write(
                    f"{mahasiswa['nama']}|"
                    f"{mahasiswa['tugas']}|"
                    f"{mahasiswa['uts']}|"
                    f"{mahasiswa['uas']}\n"
                )

        print("Data berhasil disimpan.")
        return True

    except (OSError, KeyError, TypeError):
        print("Gagal menyimpan data.")
        return False


# PROMPT AI:
# Buat fungsi untuk membaca data mahasiswa dari file teks.
# Validasi setiap baris dan lewati data yang tidak valid.

def baca_data(nama_file):
    """ Membaca data mahasiswa dari file teks. Parameter: nama_file (str): Nama file yang akan dibaca. Return: list: Data mahasiswa yang berhasil dibaca. Prasyarat: File menggunakan format nama|tugas|uts|uas. Kasus batas: File tidak ditemukan menghasilkan list kosong. Baris rusak dilewati dan dilaporkan. """
    data = []

    try:
        with open(nama_file, "r", encoding="utf-8") as file:
            for nomor, baris in enumerate(file, start=1):
                bagian = baris.rstrip("\n").split("|")

                try:
                    if len(bagian) != 4:
                        raise ValueError

                    nama = bagian[0].strip()

                    if not nama:
                        raise ValueError

                    if "|" in nama:
                        raise ValueError

                    tugas = float(bagian[1])
                    uts = float(bagian[2])
                    uas = float(bagian[3])

                    nilai = (tugas, uts, uas)

                    if not all(
                        0 <= n <= 100 for n in nilai
                    ):
                        raise ValueError

                    data.append({
                        "nama": nama,
                        "tugas": tugas,
                        "uts": uts,
                        "uas": uas
                    })

                except ValueError:
                    print(
                        f"Baris {nomor} tidak valid dan dilewati."
                    )

        print(f"Berhasil membaca {len(data)} data mahasiswa.")

    except FileNotFoundError:
        print("File belum ditemukan.")

    except OSError:
        print("Terjadi kesalahan saat membaca file.")

    return data


# PROMPT AI:
# Buat fungsi menu utama untuk menghubungkan seluruh fitur
# program rekap nilai kelas dan menangani pilihan menu salah.

def menu_utama():
    """ Menjalankan menu utama program. Parameter: Tidak ada. Return: None. Prasyarat: Seluruh fungsi pendukung telah tersedia. Kasus batas: Pilihan menu yang salah ditolak dan menu ditampilkan kembali tanpa menghentikan program. """
    data = []

    while True:
        print("\n======================================")
        print(" PROGRAM REKAP NILAI")
        print("======================================")
        print("1. Tambah Data Mahasiswa")
        print("2. Tampilkan Semua Data")
        print("3. Hitung Rata-rata Kelas")
        print("4. Tampilkan Ranking")
        print("5. Daftar Kelulusan")
        print("6. Simpan Data ke File")
        print("7. Baca Data dari File")
        print("0. Keluar")
        print("======================================")

        pilihan = input("Pilih menu: ").strip()

        if pilihan == "1":
            tambah_mahasiswa(data)

        elif pilihan == "2":
            tampilkan_data(data)

        elif pilihan == "3":
            rata = hitung_rata_rata(data)
            print(f"Rata-rata kelas: {rata:.2f}")

        elif pilihan == "4":
            tampilkan_ranking(data)

        elif pilihan == "5":
            daftar_kelulusan(data)

        elif pilihan == "6":
            simpan_data(data, NAMA_FILE)

        elif pilihan == "7":
            data = baca_data(NAMA_FILE)

        elif pilihan == "0":
            print("Terima kasih telah menggunakan program.")
            break

        else:
            print("Pilihan tidak valid. Silakan coba lagi.")


# Menjalankan program hanya ketika file dijalankan langsung.
if __name__ == "__main__":
    menu_utama()
