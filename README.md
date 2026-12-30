# workforce-intelligence-hub

## Data dummy tahun 2026

Simulasi perusahaan fiktif di Indonesia mencakup 7 departemen di 5 kota.
Pada awal tahun ada 420 karyawan. Selama 2026, 80 orang bergabung dan 60 orang keluar.
Jumlah karyawan aktif pada akhir Desember adalah 440 orang.

| File CSV | Isi per baris | Jumlah baris data |
| --- | --- | ---: |
| [Karyawan](data/raw/employees.csv) | Satu karyawan beserta gaji bulanan dalam rupiah dan tanggal masuk serta keluar | 500 |
| [Kehadiran](data/raw/monthly_attendance.csv) | Satu karyawan per bulan dengan minimal satu hari kerja terjadwal | 5.213 |
| [Jumlah karyawan](data/processed/monthly_headcount.csv) | Saldo awal, jumlah masuk, jumlah keluar, dan saldo akhir per departemen per bulan | 84 |

Gunakan `employee_id` untuk menghubungkan kehadiran dengan data karyawan.
Kolom `month` memakai tanggal pertama setiap bulan. Untuk melihat total karyawan
pada bulan tertentu, pilih satu bulan lalu jumlahkan `closing_headcount` semua departemen.

Tanggal keluar adalah hari terakhir bekerja. Karyawan yang keluar sudah dikeluarkan
dari saldo akhir bulan tersebut. Tanggal keluar kosong berarti masih aktif pada
31 Desember 2026. Hari kerja dihitung Senin sampai Jumat tanpa penyesuaian hari
libur nasional. Departemen dan gaji dianggap tetap sepanjang periode.

### Membuat ulang data

Jalankan `python scripts/generate_dummy.py` dari direktori utama dengan Python 3.10+
tanpa paket tambahan. Skrip memakai seed 2027 dan menimpa tiga CSV di atas.
Data dibuat dengan Python 3.14.0.
