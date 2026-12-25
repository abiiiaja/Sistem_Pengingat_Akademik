# Sistem Digital Manajemen Kelas

Aplikasi desktop berbasis Python dan tkinter untuk mengelola jadwal pelajaran, tugas, pengumuman, dan kas kelas SMA sederajat. Dibuat untuk tugas Pemrograman Berorientasi Objek Kelompok 8.

## Fitur

| Kode | Kebutuhan | Aktor | Menu |
|---|---|---|---|
| KF-01 | Siswa dapat melihat jadwal pelajaran harian dan mingguan | Siswa | Jadwal Pelajaran |
| KF-02 | Sistem dapat mengirim pengingat otomatis jadwal harian | Siswa | Popup dan menu Pengingat |
| KF-03 | Siswa dapat melihat daftar tugas beserta deadline dan menandai status selesai miliknya | Siswa | Daftar Tugas |
| KF-04 | Sistem dapat mengirim alarm dan notifikasi deadline tugas | Siswa | Popup dan menu Pengingat |
| KF-05 | Pengurus Kelas dapat mengelola jadwal serta menambah dan mengubah tugas kelas secara terpusat | Pengurus Kelas | Kelola Jadwal, Kelola Tugas |
| KF-06 | Sistem dapat membuat pengumuman kelas terpusat | Buat Pengumuman, Beri Peringatan |
| KF-07 | Siswa dapat mengatur preferensi notifikasi dan alarm | Siswa | Pengaturan Notifikasi |
| KF-08 | Bendahara dapat mencatat dan memonitor pembayaran kas kelas | Bendahara | Catat Pembayaran Kas, Pantau Kas |
| KF-09 | PSistem dapat mengirim pengingat pembayaran kas | Popup dan menu Pengingat |

Status tugas hanya dapat diubah oleh Pengurus Kelas. Siswa hanya melihat daftar tugas.

## Mengunduh Repositori

Pilih salah satu cara berikut untuk mendapatkan kode sumber aplikasi:

### 1. Menggunakan Git (Disarankan)
Pastikan [Git](https://git-scm.com/) sudah terpasang, lalu jalankan perintah berikut di terminal (PowerShell / Command Prompt / Bash):

```bash
git clone https://github.com/abiiiaja/Sistem_Pengingat_Akademik.git
cd Sistem_Pengingat_Akademik
```

### 2. Download ZIP
1. Buka halaman repositori ini di browser.
2. Klik tombol **Code** (berwarna hijau), lalu pilih **Download ZIP**.
3. Ekstrak file `.zip` tersebut ke folder yang diinginkan di komputer Anda.

## Menjalankan

Membutuhkan Python 3.10 atau lebih baru dengan `tkinter`. Tidak ada library tambahan.

```bash
python main.py
```

Di Ubuntu atau Debian, pasang tkinter dengan `sudo apt install python3-tk`.

### Penggunaan dengan PowerShell (Windows)

Jika Anda menggunakan Windows, Anda dapat menjalankan perintah melalui **PowerShell**:

1. Buka folder hasil clone atau ekstrak ZIP di File Explorer.
2. Klik kanan pada area kosong di dalam folder, lalu pilih **Open in Terminal** / **Open PowerShell window here** (atau ketik `powershell` pada address bar File Explorer lalu tekan **Enter**).
3. Pastikan Python sudah terpasang dan dikenali:
   ```powershell
   python --version
   ```
   *(Jika muncul error, coba gunakan `py --version` dan ganti perintah `python` di bawah menjadi `py`.)*
4. Jalankan aplikasi:
   ```powershell
   python main.py
   ```
5. Untuk memastikan modul `tkinter` sudah tersedia di instalasi Python Anda, Anda dapat mengeceknya dengan:
   ```powershell
   python -m tkinter
   ```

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

Di PowerShell, Command Prompt, atau Terminal Linux/macOS:

```bash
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