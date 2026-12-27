# G4FREE

**G4FREE** adalah proyek Python berbasis [g4f (GPT4Free)](https://github.com/xtekky/gpt4free) untuk mengintegrasikan berbagai model kecerdasan buatan (AI), membangun chatbot, dan menyediakan layanan API percakapan.

Proyek ini dirancang dengan struktur modular agar mudah dikembangkan, dikonfigurasi, dan diintegrasikan ke dalam aplikasi Python lainnya.

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![g4f](https://img.shields.io/badge/Powered%20by-g4f-00A67E)](https://github.com/xtekky/gpt4free)
[![GitHub](https://img.shields.io/badge/GitHub-G4FREE-181717?logo=github)](https://github.com/mailtiktok12345678901-blip/G4FREE)
[![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20Linux%20%7C%20macOS-blue)](https://www.python.org/downloads/)

---

## Daftar Isi

- [Tentang G4FREE](#tentang-g4free)
- [Fitur](#fitur)
- [Persyaratan Sistem](#persyaratan-sistem)
- [Instalasi](#instalasi)
- [Konfigurasi](#konfigurasi)
- [Menjalankan Aplikasi](#menjalankan-aplikasi)
- [Contoh Integrasi Python](#contoh-integrasi-python)
- [Integrasi API](#integrasi-api)
- [Struktur Proyek](#struktur-proyek)
- [Model dan Provider](#model-dan-provider)
- [Pembaruan](#pembaruan)
- [Pemecahan Masalah](#pemecahan-masalah)
- [Keamanan dan Privasi](#keamanan-dan-privasi)
- [Kontribusi](#kontribusi)
- [Lisensi](#lisensi)
- [Disclaimer](#disclaimer)

---

## Tentang G4FREE

G4FREE menyediakan fondasi untuk mengembangkan aplikasi percakapan berbasis AI menggunakan ekosistem `g4f`.

Beberapa contoh penggunaan:

- Chatbot interaktif berbasis terminal.
- Asisten AI untuk aplikasi pribadi.
- Integrasi AI ke dalam aplikasi web.
- Backend layanan percakapan.
- Eksperimen dengan berbagai model AI.
- Otomatisasi pengolahan teks.
- Prototipe aplikasi berbasis Large Language Model (LLM).

> [!NOTE]
> Ketersediaan model, batas penggunaan, biaya, dan kebutuhan autentikasi bergantung pada masing-masing provider. Nama G4FREE tidak menjamin bahwa seluruh layanan AI dapat digunakan secara gratis atau tanpa batas.

## Fitur

- **Integrasi g4f** — Menggunakan pustaka Python `g4f` sebagai dasar komunikasi dengan layanan AI.
- **Chatbot** — Mendukung pengembangan aplikasi percakapan interaktif.
- **Klien AI modular** — Memisahkan logika komunikasi dengan model dari antarmuka aplikasi.
- **Integrasi API** — Menyediakan modul khusus untuk pengembangan layanan API percakapan.
- **Konfigurasi lingkungan** — Menggunakan berkas `.env` untuk memisahkan konfigurasi dari kode sumber.
- **Struktur sederhana** — Mudah dipelajari dan dikembangkan.
- **Lintas platform** — Dapat dikembangkan pada Windows, Linux, dan macOS.
- **Manajemen dependensi** — Menggunakan `requirements.txt` untuk instalasi pustaka.

## Persyaratan Sistem

Sebelum memulai, pastikan perangkat telah memiliki:

| Komponen | Rekomendasi |
| --- | --- |
| Python | 3.10 atau lebih baru |
| pip | Versi terbaru yang kompatibel |
| Git | Versi 2.x atau lebih baru |
| RAM | Minimal 2 GB untuk penggunaan dasar |
| Koneksi internet | Diperlukan untuk provider AI daring |
| Sistem operasi | Windows, Linux, atau macOS |

Periksa versi Python dan Git:

```bash
python --version
python -m pip --version
git --version
```

Pada beberapa distribusi Linux dan macOS, gunakan `python3` sebagai pengganti `python`.

## Instalasi

### 1. Clone repository

```bash
git clone https://github.com/mailtiktok12345678901-blip/G4FREE.git
cd G4FREE
```

### 2. Buat virtual environment

Virtual environment membantu mengisolasi dependensi proyek dari instalasi Python sistem.

#### Windows

```powershell
python -m venv .venv
```

#### Linux dan macOS

```bash
python3 -m venv .venv
```

### 3. Aktifkan virtual environment

#### Windows — Command Prompt

```cmd
.venv\Scripts\activate.bat
```

#### Windows — PowerShell

```powershell
.\.venv\Scripts\Activate.ps1
```

#### Linux dan macOS

```bash
source .venv/bin/activate
```

### 4. Instal dependensi

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### 5. Verifikasi instalasi

Pastikan dependensi terpasang dengan benar:

```bash
python -m pip check
```

Periksa apakah pustaka `g4f` dapat diimpor:

```bash
python -c "import g4f; print('g4f berhasil diimpor!')"
```

Jika berhasil, terminal akan menampilkan:

```text
g4f berhasil diimpor!
```

## Konfigurasi

G4FREE menyertakan berkas `.env.example` sebagai referensi konfigurasi lingkungan.

### 1. Buat berkas `.env`

#### Windows — Command Prompt

```cmd
copy .env.example .env
```

#### Windows — PowerShell

```powershell
Copy-Item .env.example .env
```

#### Linux dan macOS

```bash
cp .env.example .env
```

### 2. Sesuaikan konfigurasi

Buka berkas `.env` menggunakan editor teks favorit Anda.

Contoh menggunakan Visual Studio Code:

```bash
code .env
```

Gunakan nama variabel dan format nilai yang tercantum dalam [`.env.example`](.env.example). Sesuaikan pengaturan dengan model dan provider yang ingin digunakan.

### 3. Simpan konfigurasi

Setelah melakukan perubahan, simpan berkas `.env` dan jalankan ulang aplikasi agar konfigurasi terbaru dapat diterapkan.

> [!IMPORTANT]
> Jangan mengunggah berkas `.env`, API key, token autentikasi, atau informasi pribadi ke repository publik. Pastikan berkas tersebut dikecualikan melalui `.gitignore`.

## Menjalankan Aplikasi

Pastikan virtual environment telah aktif dan seluruh dependensi sudah terpasang.

Jalankan aplikasi dari direktori utama repository:

```bash
python main.py
```

Ikuti petunjuk yang ditampilkan oleh aplikasi di terminal.

Untuk menghentikan proses yang sedang berjalan, tekan:

```text
Ctrl + C
```

Untuk keluar dari virtual environment:

```bash
deactivate
```

## Contoh Integrasi Python

Contoh berikut menggunakan antarmuka klien `g4f` secara langsung untuk memperlihatkan cara dasar mengirim pesan ke model AI.

### Mengirim pesan sederhana

```python
from g4f.client import Client


def main() -> None:
    client = Client()

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "user",
                "content": "Halo! Jelaskan apa itu Python dalam tiga kalimat.",
            }
        ],
    )

    print(response.choices[0].message.content)


if __name__ == "__main__":
    main()
```

Simpan sebagai `contoh.py`, kemudian jalankan:

```bash
python contoh.py
```

Nama model dalam contoh bergantung pada dukungan versi `g4f` dan provider yang tersedia. Ganti dengan model yang didukung oleh konfigurasi Anda jika diperlukan.

### Chatbot interaktif dengan riwayat percakapan

```python
from g4f.client import Client


def main() -> None:
    client = Client()
    messages = []

    print("G4FREE - Chatbot AI")
    print("Ketik 'keluar' untuk mengakhiri percakapan.\n")

    while True:
        try:
            prompt = input("Anda: ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\nPercakapan selesai.")
            break

        if prompt.lower() in {"keluar", "exit", "quit"}:
            print("Sampai jumpa!")
            break

        if not prompt:
            continue

        user_message = {
            "role": "user",
            "content": prompt,
        }

        try:
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[*messages, user_message],
            )

            answer = response.choices[0].message.content

            if not answer:
                print("AI: Respons kosong. Silakan coba kembali.\n")
                continue

            messages.extend(
                [
                    user_message,
                    {
                        "role": "assistant",
                        "content": answer,
                    },
                ]
            )

            # Batasi riwayat menjadi 10 pasangan pesan terakhir.
            messages = messages[-20:]

            print(f"AI: {answer}\n")

        except KeyboardInterrupt:
            print("\nPercakapan selesai.")
            break
        except Exception as error:
            print(
                f"Permintaan gagal ({type(error).__name__}). "
                "Periksa koneksi dan konfigurasi provider.\n"
            )


if __name__ == "__main__":
    main()
```

Contoh tersebut menyimpan riwayat percakapan di memori selama program berjalan. Riwayat akan terhapus ketika program ditutup.

Untuk implementasi menggunakan modul internal G4FREE, lihat [`g4free/client.py`](g4free/client.py).

## Integrasi API

Modul [`g4free/api.py`](g4free/api.py) merupakan bagian proyek yang ditujukan untuk integrasi layanan API percakapan.

API dapat digunakan sebagai penghubung antara aplikasi klien dan layanan AI.

### Alur komunikasi

```mermaid
flowchart LR
    A[Aplikasi Klien] --> B[API G4FREE]
    B --> C[Klien G4FREE]
    C --> D[Pustaka g4f]
    D --> E[Provider AI]
    E --> D
    D --> C
    C --> B
    B --> A
```

### Format pesan percakapan

Berikut contoh struktur data percakapan bergaya Chat Completions yang dapat digunakan sebagai referensi saat mengembangkan integrasi:

```json
{
  "model": "gpt-4o-mini",
  "messages": [
    {
      "role": "system",
      "content": "Kamu adalah asisten AI yang membantu pengguna."
    },
    {
      "role": "user",
      "content": "Jelaskan pengertian kecerdasan buatan."
    }
  ]
}
```

### Peran pesan

| Role | Keterangan |
| --- | --- |
| `system` | Instruksi mengenai perilaku asisten. |
| `user` | Pesan atau pertanyaan dari pengguna. |
| `assistant` | Respons yang dihasilkan oleh model AI. |

### Referensi implementasi

Untuk mengetahui cara menjalankan server, alamat endpoint, metode HTTP, dukungan autentikasi, dan format respons yang tersedia, lihat implementasi berikut:

- [`main.py`](main.py) — Titik masuk aplikasi.
- [`g4free/api.py`](g4free/api.py) — Implementasi layanan API.
- [`g4free/client.py`](g4free/client.py) — Implementasi komunikasi dengan layanan AI.
- [`.env.example`](.env.example) — Referensi konfigurasi lingkungan.

> [!NOTE]
> Contoh JSON di atas merupakan referensi format percakapan, bukan jaminan kompatibilitas penuh dengan API OpenAI. Gunakan skema yang didefinisikan oleh implementasi API proyek.

### Rekomendasi untuk penggunaan produksi

Sebelum menyediakan layanan API kepada pengguna lain:

- Terapkan autentikasi dan otorisasi.
- Gunakan HTTPS.
- Batasi jumlah permintaan per pengguna.
- Tetapkan batas ukuran payload.
- Validasi seluruh input.
- Gunakan timeout untuk permintaan eksternal.
- Batasi akses CORS sesuai kebutuhan aplikasi.
- Hindari pencatatan data percakapan sensitif.
- Pantau penggunaan sumber daya dan biaya provider.
- Pastikan penggunaan layanan sesuai ketentuan provider.

## Struktur Proyek

```text
G4FREE/
├── g4free/
│   ├── __init__.py
│   ├── api.py
│   └── client.py
├── .env.example
├── .gitignore
├── main.py
├── README.md
└── requirements.txt
```

### Penjelasan berkas

| Berkas | Fungsi |
| --- | --- |
| [`main.py`](main.py) | Titik masuk utama aplikasi. |
| [`g4free/__init__.py`](g4free/__init__.py) | Inisialisasi paket Python G4FREE. |
| [`g4free/client.py`](g4free/client.py) | Logika klien dan komunikasi dengan layanan AI. |
| [`g4free/api.py`](g4free/api.py) | Implementasi layanan API percakapan. |
| [`requirements.txt`](requirements.txt) | Daftar dependensi Python. |
| [`.env.example`](.env.example) | Contoh konfigurasi variabel lingkungan. |
| [`.gitignore`](.gitignore) | Daftar berkas dan direktori yang diabaikan Git. |
| [`README.md`](README.md) | Dokumentasi proyek. |

## Model dan Provider

G4FREE menggunakan ekosistem `g4f`, sehingga dukungan terhadap model dan provider mengikuti versi pustaka yang digunakan.

Untuk melihat versi `g4f` yang terpasang:

```bash
python -m pip show g4f
```

Beberapa hal yang perlu diperhatikan:

- Tidak semua model tersedia pada setiap provider.
- Sebagian provider membutuhkan akun atau API key resmi.
- Batas penggunaan dapat berubah sewaktu-waktu.
- Kecepatan respons bergantung pada jaringan dan kondisi provider.
- Dukungan fitur seperti streaming dan multimodal berbeda untuk setiap model.
- Model yang sebelumnya tersedia dapat dihentikan oleh penyedia layanan.

Gunakan layanan yang memang Anda berhak akses dan ikuti ketentuan masing-masing provider.

Dokumentasi referensi:

- [Repository resmi g4f](https://github.com/xtekky/gpt4free)
- [Paket g4f di PyPI](https://pypi.org/project/g4f/)
- [Dokumentasi Python](https://docs.python.org/3/)

## Pembaruan

### Memperbarui repository

Masuk ke direktori proyek, kemudian jalankan:

```bash
git pull --ff-only
```

Aktifkan kembali virtual environment jika belum aktif, kemudian sinkronkan dependensi:

```bash
python -m pip install -r requirements.txt
```

### Memeriksa dependensi

```bash
python -m pip check
```

### Melihat paket yang tersedia untuk diperbarui

```bash
python -m pip list --outdated
```

### Memeriksa sintaks kode

```bash
python -m compileall -q main.py g4free
```

> [!TIP]
> Periksa kompatibilitas sebelum memperbarui versi utama `g4f`. Perubahan antarmuka pustaka dapat memerlukan penyesuaian kode aplikasi.

## Pemecahan Masalah

### 1. `ModuleNotFoundError: No module named 'g4f'`

Pastikan virtual environment telah aktif, kemudian instal ulang dependensi:

```bash
python -m pip install -r requirements.txt
```

Periksa lokasi interpreter yang sedang digunakan:

```bash
python -c "import sys; print(sys.executable)"
```

### 2. `ModuleNotFoundError: No module named 'g4free'`

Pastikan perintah dijalankan dari direktori utama repository:

```bash
cd G4FREE
python main.py
```

Periksa apakah direktori `g4free` dan berkas `__init__.py` tersedia.

### 3. Python tidak ditemukan

Pada Windows:

```powershell
py --version
```

Pada Linux atau macOS:

```bash
python3 --version
```

Jika Python belum terpasang, unduh melalui [python.org](https://www.python.org/downloads/).

### 4. Virtual environment gagal dibuat di Ubuntu atau Debian

Instal paket `venv`:

```bash
sudo apt update
sudo apt install python3-venv
```

Kemudian buat ulang virtual environment:

```bash
python3 -m venv .venv
```

### 5. Model tidak tersedia

Kemungkinan penyebab:

- Nama model tidak didukung.
- Provider sedang mengalami gangguan.
- Model sudah tidak tersedia.
- Konfigurasi autentikasi belum lengkap.
- Versi `g4f` tidak kompatibel.

Periksa dokumentasi provider dan gunakan model yang tersedia untuk akun Anda.

### 6. `429 Too Many Requests`

Permintaan telah mencapai batas penggunaan provider.

Solusi:

- Tunggu hingga batas penggunaan diperbarui.
- Kurangi frekuensi permintaan.
- Periksa kuota akun.
- Gunakan mekanisme retry dengan jeda yang sesuai.
- Ikuti kebijakan penggunaan provider.

### 7. `401 Unauthorized` atau `403 Forbidden`

Periksa apakah:

- Provider membutuhkan autentikasi.
- Kredensial resmi telah dikonfigurasi dengan benar.
- Akun memiliki izin untuk menggunakan model tersebut.
- Token atau API key masih berlaku.

Jangan membagikan kredensial ketika melaporkan masalah.

### 8. Respons AI lambat atau mengalami timeout

- Periksa koneksi internet.
- Periksa status layanan provider.
- Kurangi panjang riwayat percakapan.
- Gunakan model yang lebih ringan jika tersedia.
- Coba kembali setelah beberapa saat.

### 9. Konfigurasi `.env` tidak terbaca

Pastikan:

- Nama berkas adalah `.env`, bukan `.env.txt`.
- Berkas berada di direktori yang sesuai.
- Nama variabel mengikuti `.env.example`.
- Nilai konfigurasi ditulis dengan format yang benar.
- Aplikasi telah dijalankan ulang setelah perubahan.

### 10. Konflik dependensi Python

Periksa konflik:

```bash
python -m pip check
```

Jika diperlukan, buat virtual environment baru dan instal kembali dependensi sesuai `requirements.txt`.

## Keamanan dan Privasi

Keamanan data merupakan tanggung jawab penting dalam pengembangan aplikasi berbasis AI.

### Praktik yang disarankan

- Simpan kredensial dalam variabel lingkungan.
- Jangan menuliskan API key langsung di kode sumber.
- Jangan memasukkan `.env` ke dalam Git.
- Gunakan kredensial dengan izin minimum yang diperlukan.
- Perbarui dependensi secara berkala.
- Jangan mengirim informasi rahasia ke provider yang tidak tepercaya.
- Tinjau kebijakan privasi provider sebelum mengirim data pengguna.
- Perlakukan keluaran model sebagai data yang belum terverifikasi.
- Jangan menjalankan kode yang dihasilkan AI secara otomatis tanpa pemeriksaan.
- Gunakan kontrol akses apabila API dapat diakses melalui jaringan.

Untuk memastikan `.env` diabaikan oleh Git:

```bash
git check-ignore .env
```

Jika konfigurasi `.gitignore` sesuai, perintah tersebut akan menampilkan:

```text
.env
```

> [!WARNING]
> Jika API key atau token pernah dipublikasikan, segera cabut atau rotasi kredensial tersebut melalui layanan resmi provider. Menghapusnya dari berkas terbaru saja tidak menghapusnya dari riwayat Git.

## Kontribusi

Kontribusi berupa perbaikan bug, peningkatan dokumentasi, penambahan fitur, dan pengujian sangat dipersilakan.

### Cara berkontribusi

1. Fork repository ini.
2. Clone hasil fork ke komputer Anda.
3. Buat branch baru.
4. Lakukan perubahan.
5. Uji perubahan.
6. Commit dan push.
7. Buat Pull Request.

Contoh alur kerja:

```bash
git switch -c fitur/perbaikan-chatbot
```

Setelah melakukan perubahan, periksa sintaks dan dependensi:

```bash
python -m compileall -q main.py g4free
python -m pip check
```

Periksa perubahan sebelum melakukan commit:

```bash
git status
git diff
```

Tambahkan perubahan yang relevan:

```bash
git add -p
git commit -m "feat: meningkatkan penanganan respons chatbot"
git push -u origin fitur/perbaikan-chatbot
```

Kemudian buat Pull Request melalui GitHub.

### Pedoman kontribusi

- Gunakan gaya penulisan kode yang konsisten dengan PEP 8.
- Gunakan nama fungsi dan variabel yang mudah dipahami.
- Tambahkan dokumentasi untuk fitur baru.
- Hindari penambahan dependensi yang tidak diperlukan.
- Jangan menyertakan kredensial maupun data pribadi.
- Jelaskan perubahan dan cara pengujiannya dalam Pull Request.
- Pertahankan kompatibilitas dengan konfigurasi proyek apabila memungkinkan.

### Melaporkan masalah

Gunakan halaman [GitHub Issues](https://github.com/mailtiktok12345678901-blip/G4FREE/issues) untuk melaporkan bug atau mengajukan fitur.

Sertakan informasi berikut:

- Sistem operasi.
- Versi Python.
- Versi `g4f`.
- Langkah untuk mereproduksi masalah.
- Hasil yang diharapkan.
- Hasil yang diperoleh.
- Pesan kesalahan yang sudah dibersihkan dari informasi sensitif.

## Roadmap

Berikut beberapa rencana pengembangan yang dapat dipertimbangkan:

- [ ] Dukungan streaming respons AI.
- [ ] Pemilihan model melalui terminal.
- [ ] Manajemen riwayat percakapan.
- [ ] Penyimpanan percakapan menggunakan SQLite.
- [ ] Antarmuka web interaktif.
- [ ] Dokumentasi API menggunakan OpenAPI.
- [ ] Autentikasi API.
- [ ] Rate limiting.
- [ ] Dukungan Docker dan Docker Compose.
- [ ] Pengujian otomatis menggunakan pytest.
- [ ] Continuous Integration menggunakan GitHub Actions.
- [ ] Dukungan konfigurasi beberapa provider.
- [ ] Dukungan percakapan multimodal.

## Lisensi

Repository ini belum menyertakan berkas `LICENSE`.

Sebelum menggunakan, mendistribusikan, atau memodifikasi kode di luar hak yang diberikan oleh ketentuan platform, pastikan Anda memperoleh izin yang sesuai dari pemilik repository.

Seluruh dependensi pihak ketiga tetap tunduk pada lisensi masing-masing.

## Disclaimer

G4FREE merupakan proyek independen untuk pengembangan dan pembelajaran integrasi kecerdasan buatan.

- Proyek ini tidak berafiliasi secara resmi dengan OpenAI, Google, Anthropic, atau penyedia model AI lainnya.
- Ketersediaan dan kualitas respons bergantung pada layanan pihak ketiga.
- Tidak ada jaminan bahwa setiap model atau provider akan selalu tersedia.
- Pengguna bertanggung jawab untuk mematuhi hukum, lisensi, serta ketentuan penggunaan layanan yang berlaku.
- Respons AI dapat mengandung kesalahan dan perlu diverifikasi sebelum digunakan untuk keputusan penting.
- Gunakan hanya layanan dan kredensial yang Anda miliki atau berhak gunakan.

## Kredit

Terima kasih kepada seluruh pengembang dan komunitas yang berkontribusi pada ekosistem Python dan kecerdasan buatan.

- [Python](https://www.python.org/) — Bahasa pemrograman utama.
- [g4f / GPT4Free](https://github.com/xtekky/gpt4free) — Pustaka integrasi layanan AI.
- [GitHub](https://github.com/) — Platform pengembangan dan kolaborasi.

---

## Dukungan

Jika proyek ini bermanfaat, Anda dapat mendukung pengembangannya dengan memberikan **Star** pada repository, melaporkan bug, atau mengirimkan kontribusi.

- **Repository:** [G4FREE](https://github.com/mailtiktok12345678901-blip/G4FREE)
- **Pengembang:** [@mailtiktok12345678901-blip](https://github.com/mailtiktok12345678901-blip)
- **Laporan masalah:** [Issues](https://github.com/mailtiktok12345678901-blip/G4FREE/issues)
- **Kontribusi:** [Pull Requests](https://github.com/mailtiktok12345678901-blip/G4FREE/pulls)

---

<p align="center">
  <strong>G4FREE</strong><br>
  Integrasi AI, Chatbot, dan API Percakapan dengan Python.
</p>

---
<p align="center"><a href="[https://purplegpt.org](https://purplegpt.org)"><img src="[https://purplegpt.org/static/logo.png](https://purplegpt.org/static/logo.png)" alt="PurpleGPT" width="24" height="24" /></a><br/><sub>Built with <a href="[https://purplegpt.org](https://purplegpt.org)"><b>PurpleGPT</b></a></sub></p>
