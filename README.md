# Praktikum 2 - The Knight's Tour

Program Python untuk mencari rute **Knight's Tour**: bidak kuda diletakkan di sebuah kotak, lalu berjalan dengan gerakan kuda sampai mengunjungi **semua kotak papan tepat satu kali**.

Ada dua jenis tour yang bisa dipilih:

| Jenis | Aturan |
|---|---|
| **Open tour** | Kuda boleh berhenti di kotak mana saja. |
| **Closed tour** | Kuda berhenti di kotak yang *menyerang* (bisa melompat ke) kotak awal, sehingga rutenya membentuk lingkaran tertutup. |

Hasilnya ditampilkan sebagai papan bernomor, daftar rute, animasi di terminal, dan gambar rute berformat SVG.

---

## Cara Menjalankan

Buka terminal di folder tempat file berada, lalu jalankan:

```bash
py knights_tour.py
```

## Alur Penggunaan

Setelah program jalan, menu utama muncul:

```
------ The Knight's Tour ------

1. Jalankan tour
2. Keluar

Pilih:
```

Ketik `1` lalu Enter untuk mulai. Ketik `2` untuk keluar.

Program lalu menanyakan empat hal berurutan:

### Langkah 1: Ukuran papan

```
*Enter tanpa input = 8
Ukuran papan (4-12):
```

- Ketik angka **4 sampai 12**, misalnya `6` untuk papan 6×6.
- Kosongkan (langsung Enter) untuk memakai ukuran standar **8×8**.

### Langkah 2: Kotak awal

```
*Enter tanpa input = acak
Kotak awal (baris,kolom: 0-7):
```

Tulis posisi awal kuda dalam bentuk **`baris,kolom`**, dengan **angka mulai dari 0**. Baris 0 ada di paling atas dan kolom 0 ada di paling kiri. Kosongkan untuk memilih kotak **acak**.

Contoh pada papan 8×8 (rentang valid `0-7`):

| Ketik | Posisi kuda |
|---|---|
| `0,0` | pojok kiri atas |
| `0,7` | pojok kanan atas |
| `7,0` | pojok kiri bawah |
| `7,7` | pojok kanan bawah |
| `3,4` | baris ke-4 dari atas, kolom ke-5 dari kiri |

Pemisahnya boleh koma atau spasi, jadi `3,4` dan `3 4` sama saja. 

```
        kolom 0  1  2  3  4  5  6  7
baris 0    [0,0]                [0,7]
      1
      2
      3             [3,4]
      ...
      7    [7,0]                [7,7]
```

### Langkah 3: Jenis tour

```
Jenis tour:
(o)pen / (c)losed [o/c]:
```

Ketik `o` untuk open tour atau `c` untuk closed tour.

### Langkah 4: Lihat hasil

Program mencari rute, lalu menampilkan hasilnya. Setelah itu ada tiga pertanyaan opsional (jawab `y` atau `n`):

1. **Animasikan rute di terminal?** Menampilkan kuda berjalan langkah demi langkah.
2. **Simpan gambar rute (.svg)?** Menyimpan gambar papan dengan garis rute.
3. **Buka gambar di browser?** Muncul jika gambar disimpan. Gambar langsung terbuka di browser.

Setelah selesai, program kembali ke menu utama sehingga kamu bisa mencoba tour lain.

---

## Animasi Terminal

Papan digambar ulang di tempat yang sama pada setiap langkah, sehingga kuda terlihat berjalan.

- **Hijau**: kotak awal
- **Merah**: posisi kuda sekarang
- Kotak yang belum dikunjungi kosong, lalu terisi nomor urut satu per satu.

## Gambar SVG

Gambar disimpan di **folder tempat kamu menjalankan program**, dengan nama:

```
tour_<ukuran>x<ukuran>_<open|closed>.svg      contoh: tour_8x8_closed.svg
```

Isinya papan catur dengan garis rute biru, nomor urut di tiap kotak, titik **hijau** di kotak awal, dan titik **merah** di kotak akhir. Pada closed tour ada garis putus-putus dari kotak akhir kembali ke kotak awal. File `.svg` bisa dibuka dengan browser apa pun.

Jika menyimpan dengan ukuran dan jenis yang sama, file lama akan **tertimpa**.

---

## Cara Kerja Singkat

Program memakai **backtracking** dengan **heuristik Warnsdorff**:

1. Dari kotak sekarang, hitung kotak tujuan yang mungkin dari 8 lompatan kuda.
2. **Urutkan** kandidat berdasarkan jumlah kotak lanjutan yang tersisa (paling sedikit dicoba duluan). Ini aturan Warnsdorff, supaya kotak yang sulit dijangkau tidak tertinggal di akhir.
3. Coba satu kandidat. Jika buntu, **mundur** dan coba kandidat lain (backtracking).
4. Open tour berhasil saat semua kotak terisi. Closed tour berhasil jika, setelah semua kotak terisi, kotak terakhir menyerang kotak awal.

Untuk closed tour, program mencari satu siklus lalu **memutar** daftar rutenya agar dimulai dari kotak awal pilihanmu, karena siklus boleh dimulai dari kotak mana saja.
