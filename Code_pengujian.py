import unittest
import tempfile
import os
from unittest.mock import patch

from program import (
    input_nilai,
    hitung_nilai_akhir,
    tentukan_grade,
    tentukan_status,
    hitung_rata_rata,
    tampilkan_ranking,
    simpan_data,
    baca_data
)


class TestProgramRekapNilai(unittest.TestCase):

    def setUp(self):
        self.data = [
            {
                "nama": "Andi",
                "tugas": 80,
                "uts": 70,
                "uas": 90
            }
        ]

    def test_hitung_nilai_normal(self):
        self.assertEqual(
            hitung_nilai_akhir(80, 70, 90),
            80
        )

    def test_nilai_nol(self):
        self.assertEqual(
            hitung_nilai_akhir(0, 0, 0),
            0
        )

    def test_nilai_seratus(self):
        self.assertEqual(
            hitung_nilai_akhir(100, 100, 100),
            100
        )

    def test_grade(self):
        self.assertEqual(tentukan_grade(90), "A")
        self.assertEqual(tentukan_grade(80), "B")
        self.assertEqual(tentukan_grade(70), "C")
        self.assertEqual(tentukan_grade(60), "D")
        self.assertEqual(tentukan_grade(40), "E")

    def test_batas_grade(self):
        self.assertEqual(tentukan_grade(85), "A")
        self.assertEqual(tentukan_grade(75), "B")
        self.assertEqual(tentukan_grade(65), "C")
        self.assertEqual(tentukan_grade(50), "D")

    def test_kelulusan(self):
        self.assertEqual(tentukan_status(65), "Lulus")
        self.assertEqual(
            tentukan_status(64.99),
            "Tidak Lulus"
        )

    def test_rata_rata_kosong(self):
        self.assertEqual(hitung_rata_rata([]), 0)

    def test_rata_rata_normal(self):
        self.assertEqual(hitung_rata_rata(self.data), 80)

    def test_input_huruf_dan_valid(self):
        with patch("builtins.input", side_effect=["abc", "80"]):
            self.assertEqual(input_nilai("Nilai: "), 80)

    def test_input_negatif_dan_valid(self):
        with patch("builtins.input", side_effect=["-5", "75"]):
            self.assertEqual(input_nilai("Nilai: "), 75)

    def test_input_lebih_dari_seratus(self):
        with patch("builtins.input", side_effect=["110", "100"]):
            self.assertEqual(input_nilai("Nilai: "), 100)

    def test_ranking(self):
        data = [
            {"nama": "Andi", "tugas": 80, "uts": 80, "uas": 80},
            {"nama": "Budi", "tugas": 90, "uts": 90, "uas": 90},
            {"nama": "Citra", "tugas": 80, "uts": 80, "uas": 80}
        ]

        hasil = tampilkan_ranking(data)

        self.assertEqual(hasil[0]["nama"], "Budi")
        self.assertEqual(hasil[1]["nama"], "Andi")

    def test_simpan_dan_baca(self):
        with tempfile.TemporaryDirectory() as folder:
            nama_file = os.path.join(folder, "uji.txt")

            self.assertTrue(
                simpan_data(self.data, nama_file)
            )

            hasil = baca_data(nama_file)

            self.assertEqual(len(hasil), 1)
            self.assertEqual(hasil[0]["nama"], "Andi")

    def test_file_tidak_ditemukan(self):
        with tempfile.TemporaryDirectory() as folder:
            nama_file = os.path.join(folder, "tidak_ada.txt")

            hasil = baca_data(nama_file)

            self.assertEqual(hasil, [])

    def test_file_kosong(self):
        with tempfile.TemporaryDirectory() as folder:
            nama_file = os.path.join(folder, "kosong.txt")

            open(nama_file, "w", encoding="utf-8").close()

            hasil = baca_data(nama_file)

            self.assertEqual(hasil, [])

    def test_file_rusak(self):
        with tempfile.TemporaryDirectory() as folder:
            nama_file = os.path.join(folder, "rusak.txt")

            with open(nama_file, "w", encoding="utf-8") as file:
                file.write("Andi|80|70|90\n")
                file.write("DataTidakValid\n")

            hasil = baca_data(nama_file)

            self.assertEqual(len(hasil), 1)
            self.assertEqual(hasil[0]["nama"], "Andi")


if __name__ == "__main__":
    unittest.main(verbosity=2)
