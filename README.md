# 🛡️ Android System Optimizer (ASO) v1.1
**Professional System-Level Ad-Blocking & Maintenance Tool**

Android System Optimizer (ASO) adalah utilitas teknis untuk meningkatkan privasi dan performa perangkat Android melalui protokol ADB (Android Debug Bridge). Tool ini bekerja di level sistem untuk memfilter trafik iklan dan melakukan pemeliharaan browser secara otomatis.

---

## ⚙️ Cara Kerja Aplikasi (Technical Workflow)

Aplikasi ini berfungsi sebagai jembatan instruksi antara Workstation (PC) dan Android OS:

1.  **Handshake Protocol:** Aplikasi melakukan ping berkelanjutan melalui server ADB untuk mendeteksi ID perangkat. Begitu terdeteksi, sistem akan mengunci jalur komunikasi RSA.
2.  **DNS Injection:** Saat aktivasi, aplikasi menyuntikkan perintah ke database setting global Android untuk mengubah `private_dns_mode` menjadi mode `hostname` dan mengisi endpoint `dns.adguard.com`.
3.  **Encrypted Filtering:** Setelah aktif, setiap permintaan domain (DNS Request) dari HP akan difilter melalui tunnel terenkripsi (DNS-over-TLS). Domain yang terdaftar sebagai server iklan/pelacak akan diblokir sebelum konten sempat diunduh ke layar.
4.  **Partition Wipe:** Fitur Cleaner menjalankan perintah `pm clear` yang akan menghentikan proses aplikasi secara paksa, menghapus database SQLite lokal (history), dan membersihkan folder cache di direktori sistem `/data/user/0/`.

---

## 🚀 Panduan Penggunaan (Step-by-Step)

Ikuti prosedur berikut untuk hasil optimasi maksimal:

### 1. Persiapan Perangkat (Inisialisasi)
* Aktifkan **USB Debugging** pada HP (Settings > About Phone > Tap Build Number 7x > Developer Options).
* Hubungkan HP ke PC. Pastikan status di Tool berubah menjadi **"● HP TERHUBUNG"** (Hijau).
* Berikan izin (Allow RSA Key) pada layar HP jika muncul perintah otorisasi.

### 2. Audit Sistem (Cek Status)
* Klik tombol **"CEK STATUS DNS SEKARANG"**.
* Tool akan membaca memori sistem untuk melihat apakah sudah ada proteksi yang terpasang atau masih dalam mode default (Otomatis).

### 3. Eksekusi Proteksi (DNS Patching)
* Klik tombol **"AKTIFKAN ADGUARD DNS"**.
* Tunggu Progress Bar mencapai 100%. Tool akan otomatis mengetikkan konfigurasi ke sistem HP Anda. Status akan berubah menjadi **"AKTIF: AdGuard DNS"**.

### 4. Optimasi Akhir (Deep Cleaning)
* Klik tombol **"BERSIHKAN SEMUA DATA BROWSER"**.
* **Penting:** Langkah ini wajib dilakukan untuk membuang "sampah" iklan yang sudah tersimpan di memori cache browser sebelum DNS diaktifkan.

---

## 🛠️ Fitur Utama
* **System-Wide Ad-Blocking:** Menambal celah iklan di Apps, Game, dan Web via DNS-over-TLS.
* **Real-Time DNS Audit:** Verifikasi langsung status keamanan jaringan pada perangkat.
* **Deep Cache Purge:** Pembersihan total data pelacak pada Chrome, Firefox, Edge, Brave, dll.
* **One-Touch Recovery:** Tombol Reset untuk mengembalikan pengaturan jaringan ke default pabrik.
* **Live Connection Monitor:** Deteksi otomatis status koneksi hardware USB.

---

## 📦 Cara Membuat File Executable (.exe)

Jika Anda ingin mendistribusikan tool ini sebagai aplikasi mandiri di Windows, ikuti langkah-langkah **PyInstaller** berikut:

1.  **Instal PyInstaller:**
    Buka Terminal/CMD dan ketik:
    ```bash
    pip install pyinstaller
    ```

2.  **Build Application:**
    Jalankan perintah ini di dalam folder proyek Anda untuk menggabungkan script dan file ADB:
    ```bash
    pyinstaller --noconsole --onefile --add-binary "adb.exe;." --add-binary "AdbWinApi.dll;." --add-binary "AdbWinUsbApi.dll;." Optimizer.py
    ```
    *Keterangan parameter:*
    * `--noconsole`: Menghilangkan jendela hitam (CMD) saat aplikasi dibuka.
    * `--onefile`: Menjadikan seluruh aplikasi hanya dalam satu file .exe tunggal.
    * `--add-binary`: Memasukkan file mesin ADB langsung ke dalam paket .exe.

3.  **Lokasi Hasil:**
    Setelah proses selesai, buka folder bernama **`dist`**. Di dalamnya akan terdapat file **`Optimizer.exe`** yang sudah siap digunakan secara portable.

---


---

## 📂 Struktur Direktori
Pastikan file berikut berada dalam satu folder yang sama:
```text
/SystemOptimizer
├── adb.exe                # ADB Binaries
├── AdbWinApi.dll          # Driver Interface
├── AdbWinUsbApi.dll       # Driver Interface
└── Optimizer.py           # Source Code Aplikasi
