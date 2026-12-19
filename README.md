# Sistem Digital Manajemen Kelas

Aplikasi desktop berbasis Python dan tkinter untuk mengelola jadwal pelajaran, tugas, pengumuman, dan kas kelas SMA sederajat. Dibuat untuk tugas Pemrograman Berorientasi Objek Kelompok 8.

## Fitur

| Kode | Kebutuhan | Aktor | Menu |
|---|---|---|---|
| KF-01 | Lihat jadwal harian dan mingguan | Siswa | Jadwal Pelajaran |
| KF-02 | Pengingat otomatis jadwal harian | Siswa | Popup dan menu Pengingat |
| KF-03 | Daftar tugas beserta deadline | Siswa | Daftar Tugas |
| KF-04 | Alarm dan notifikasi deadline tugas | Siswa | Popup dan menu Pengingat |
| KF-05 | Kelola jadwal dan tugas kelas | Pengurus Kelas | Kelola Jadwal, Kelola Tugas |
| KF-06 | Pengumuman kelas terpusat | Pengurus Kelas | Buat Pengumuman, Beri Peringatan |
| KF-07 | Preferensi notifikasi dan alarm | Siswa | Pengaturan Notifikasi |
| KF-08 | Catat dan pantau pembayaran kas | Bendahara | Catat Pembayaran Kas, Pantau Kas |
| KF-09 | Pengingat pembayaran kas | Siswa | Popup dan menu Pengingat |

Status tugas hanya dapat diubah oleh Pengurus Kelas. Siswa hanya melihat daftar tugas.

## Menjalankan

Membutuhkan Python 3.10 atau lebih baru dengan tkinter. Tidak ada library tambahan.

```
python main.py
```

Di Ubuntu atau Debian, pasang tkinter dengan `sudo apt install python3-tk`.

Data disimpan di memori, sehingga kembali ke data contoh setiap aplikasi dijalankan ulang.

## Akun contoh

Password semua akun: `rahasia`

| ID | Nama | Peran |
|---|---|---|
| S01 | Budi | Siswa |
| S02 | Dewi | Siswa |
| S03 | Eko | Siswa |
| P01 | Ani | Pengurus Kelas (Sekretaris) |
| P02 | Dimas | Pengurus Kelas (Ketua) |
| B01 | Citra | Bendahara |

Data contoh dibuat relatif terhadap waktu aplikasi dijalankan, sehingga popup pengingat jadwal dan tugas langsung muncul saat Budi login.

## Pengujian

```
python -m unittest discover -s tests -t .
```

Smoke test GUI otomatis dilewati jika tampilan grafis tidak tersedia. Di server tanpa layar, jalankan dengan `xvfb-run -a python -m unittest discover -s tests -t .`.

## Struktur

```
main.py                    titik masuk aplikasi
models/                    10 class dan interface hasil rancangan Bab III
layanan/penyimpanan.py     penyimpanan data in-memory
layanan/pengingat.py       pengumpul pengingat jadwal, tugas, dan kas
layanan/data_contoh.py     data contoh tiga aktor
gui/                       antarmuka tkinter
tests/                     unit test, skenario use case, dan smoke test GUI
```

## Penyesuaian terhadap rancangan

- Method yang pada rancangan bertipe `void` dan menampilkan data (misalnya `melihatJadwal()`, `tampilkanMenu()`) mengembalikan data agar dapat ditampilkan oleh GUI.
- Atribut private dilengkapi getter dan setter seperlunya, misalnya `getJudulTugas()` dan `setStatusSelesai()`.
- Relasi pada Tabel 3.12 diwujudkan lewat atribut private di `Siswa` (preferensi dan daftar kas) dan penyimpanan data kelas di `layanan/penyimpanan.py`.
- Class GUI tkinter berada di luar sepuluh class domain pada Bab III.
