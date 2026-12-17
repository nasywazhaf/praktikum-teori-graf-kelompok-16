import os
import random
import time
import webbrowser

GERAKAN = [(2, 1), (1, 2), (-1, 2), (-2, 1),
           (-2, -1), (-1, -2), (1, -2), (2, -1)]     # 8 lompatan kuda
BATAS_PENCARIAN = 2_000_000                          # batas backtracking
UKURAN_MAKS = 12


class BatasTerlampaui(Exception):
    pass


def langkah_kuda(n, r, c):
    """Semua kotak tujuan yang masih di dalam papan dari posisi (r, c)."""
    hasil = []
    for dr, dc in GERAKAN:
        rr, cc = r + dr, c + dc
        if 0 <= rr < n and 0 <= cc < n:
            hasil.append((rr, cc))
    return hasil


def menyerang(n, a, b):
    """True jika kuda di kotak a dapat melompat ke kotak b."""
    return b in langkah_kuda(n, a[0], a[1])


def derajat(n, papan, r, c):
    """Aturan Warnsdorff: jumlah kotak tujuan yang belum dikunjungi dari (r, c)."""
    return sum(1 for rr, cc in langkah_kuda(n, r, c) if papan[rr][cc] == 0)


def cari_tour(n, awal, tutup, batas=BATAS_PENCARIAN):
    """Cari tour. Mengembalikan (rute, papan, percobaan); rute None jika gagal."""
    papan = [[0] * n for _ in range(n)]
    papan[awal[0]][awal[1]] = 1
    rute = [awal]
    percobaan = [0]

    def jelajah(r, c, k):
        percobaan[0] += 1
        if percobaan[0] > batas:
            raise BatasTerlampaui()
        if k == n * n:                                   # semua kotak terkunjungi
            return (not tutup) or menyerang(n, (r, c), awal)
        kandidat = [(rr, cc) for rr, cc in langkah_kuda(n, r, c)
                    if papan[rr][cc] == 0]
        kandidat.sort(key=lambda p: derajat(n, papan, p[0], p[1]))
        for rr, cc in kandidat:                          # derajat terkecil dulu
            papan[rr][cc] = k + 1
            rute.append((rr, cc))
            if jelajah(rr, cc, k + 1):
                return True
            rute.pop()                                   # backtrack
            papan[rr][cc] = 0
        return False

    ok = jelajah(awal[0], awal[1], 1)
    return (rute, papan, percobaan[0]) if ok else (None, None, percobaan[0])


def putar_rute(n, rute, awal):
    """Closed tour berbentuk siklus: boleh dimulai dari kotak mana saja.
    Putar daftar rute agar dimulai dari kotak awal yang diminta."""
    i = rute.index(awal)
    baru = rute[i:] + rute[:i]
    papan = [[0] * n for _ in range(n)]
    for no, (r, c) in enumerate(baru, 1):
        papan[r][c] = no
    return baru, papan


def cari_closed_tour(n, awal):
    """Closed tour: cari satu siklus (coba beberapa kotak acuan dengan batas
    percobaan kecil), lalu putar agar dimulai dari kotak awal."""
    total = 0
    acuan = [awal] + [(r, c) for r in range(n) for c in range(n) if (r, c) != awal]
    for ref in acuan:
        try:
            rute, papan, p = cari_tour(n, ref, True, batas=5000)
        except BatasTerlampaui:
            total += 5000
            continue
        total += p
        if rute is not None:
            rute, papan = putar_rute(n, rute, awal)
            return rute, papan, total
    return None, None, total


def validasi(n, rute, tutup):
    """Periksa: semua kotak sekali, tiap langkah lompatan kuda, closed -> menyerang awal."""
    if len(rute) != n * n or len(set(rute)) != n * n:
        return False
    for a, b in zip(rute, rute[1:]):
        if not menyerang(n, a, b):
            return False
    return (not tutup) or menyerang(n, rute[-1], rute[0])


def notasi(n, r, c):
    """Tampilkan kotak sebagai (baris,kolom), mulai dari 0.
    (0,0) = pojok kiri atas. Parameter n dipertahankan agar pemanggilan lain tetap sama."""
    return f"({r},{c})"


def baca_koordinat(n, teks):
    """Ubah '0,0' atau '0 0' (baris,kolom, mulai dari 0) menjadi (baris, kolom).
    ValueError jika tidak valid."""
    bagian = teks.replace(",", " ").split()
    if len(bagian) != 2:
        raise ValueError
    r, c = int(bagian[0]), int(bagian[1])      # int('abc') otomatis ValueError
    if not (0 <= r < n and 0 <= c < n):
        raise ValueError
    return (r, c)


def cetak_papan(n, papan):
    lebar = len(str(n * n))
    for r in range(n):
        print(" ".join(str(papan[r][c]).rjust(lebar) for c in range(n)))


def cetak_rute(n, rute):
    bagian = [f"{i}.{notasi(n, r, c)}" for i, (r, c) in enumerate(rute, 1)]
    for i in range(0, len(bagian), 8):
        print("  " + "  ".join(bagian[i:i + 8]))


def animasi_terminal(n, rute, jeda=0.08):
    """Animasikan rute kuda di terminal memakai warna ANSI.
    Hijau = kotak awal, merah = posisi kuda sekarang."""
    os.system("")                         # mengaktifkan warna ANSI di Windows
    w = len(str(n * n))
    urutan = {kotak: i for i, kotak in enumerate(rute, 1)}
    print("\033[2J", end="")               # bersihkan layar
    for k in range(1, len(rute) + 1):
        keluaran = ["\033[H"]               # kursor ke pojok kiri atas
        for r in range(n):
            sel = []
            for c in range(n):
                no = urutan[(r, c)]
                if no == k:
                    warna = "41;97"          # posisi kuda sekarang
                elif no == 1:
                    warna = "42;30"          # kotak awal
                elif (r + c) % 2 == 0:
                    warna = "48;5;223;30"    # kotak terang
                else:
                    warna = "48;5;137;30"    # kotak gelap
                teks = str(no).rjust(w) if no <= k else " " * w
                sel.append(f"\033[{warna}m {teks} \033[0m")
            keluaran.append("".join(sel))
        keluaran.append(f"\nLangkah {k}/{len(rute)}  ({notasi(n, *rute[k-1])})   ")
        print("\n".join(keluaran), flush=True)
        time.sleep(jeda)
    print("\nHijau = kotak awal | Merah = kotak akhir")


def simpan_gambar(n, rute, tutup, nama):
    """Gambar rute sebagai file SVG (tanpa library tambahan)."""
    s = 60
    ukuran = n * s
    p = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{ukuran}" height="{ukuran}">']
    for r in range(n):
        for c in range(n):
            warna = "#f0d9b5" if (r + c) % 2 == 0 else "#b58863"
            p.append(f'<rect x="{c*s}" y="{r*s}" width="{s}" height="{s}" fill="{warna}"/>')
    titik = " ".join(f"{c*s + s//2},{r*s + s//2}" for r, c in rute)
    p.append(f'<polyline points="{titik}" fill="none" stroke="#1a4fa0" stroke-width="2"/>')
    if tutup:   # garis penutup dari kotak akhir ke kotak awal
        (r1, c1), (r2, c2) = rute[-1], rute[0]
        p.append(f'<line x1="{c1*s+s//2}" y1="{r1*s+s//2}" x2="{c2*s+s//2}" '
                 f'y2="{r2*s+s//2}" stroke="#1a4fa0" stroke-width="2" stroke-dasharray="6 4"/>')
    for i, (r, c) in enumerate(rute, 1):
        p.append(f'<text x="{c*s+3}" y="{r*s+12}" font-size="10" fill="#222">{i}</text>')
    r0, c0 = rute[0]
    r1, c1 = rute[-1]
    p.append(f'<circle cx="{c0*s+s//2}" cy="{r0*s+s//2}" r="7" fill="#1b8a3a"/>')
    p.append(f'<circle cx="{c1*s+s//2}" cy="{r1*s+s//2}" r="7" fill="#c0392b"/>')
    p.append("</svg>")
    with open(nama, "w", encoding="utf-8") as f:
        f.write("\n".join(p))


def tanya_ukuran():
    teks = input("*Enter tanpa input = 8 \nUkuran papan (4-12): ").strip()
    if teks == "":
        return 8
    n = int(teks)
    if not (4 <= n <= UKURAN_MAKS):
        raise ValueError
    return n


def main():
    print("------ The Knight's Tour ------")
    while True:
        print("\n1. Jalankan tour  \n2. Keluar")
        if input("\nPilih: ").strip() != "1":
            print("Thank you!")
            break
        try:
            n = tanya_ukuran()
        except ValueError:
            print("Ukuran tidak valid.")
            continue
        teks = input(f"*Enter tanpa input = acak\nKotak awal (baris,kolom: 0-{n - 1}): ").strip()
        try:
            awal = baca_koordinat(n, teks) if teks else (random.randrange(n), random.randrange(n))
        except ValueError:
            print("Kotak awal tidak valid.")
            continue
        jenis = input("Jenis tour: \n(o)pen / (c)losed [o/c]: ").strip().lower()
        if jenis not in ("o", "c"):
            print("Pilihan jenis tidak valid.")
            continue
        tutup = (jenis == "c")
        if tutup and n % 2 == 1:
            print("Closed tour tidak mungkin pada papan berukuran ganjil.")
            continue

        print(f"Mulai dari {notasi(n, *awal)}, jenis {'closed' if tutup else 'open'}...")
        try:
            if tutup:
                rute, papan, percobaan = cari_closed_tour(n, awal)
            else:
                rute, papan, percobaan = cari_tour(n, awal, False)
        except BatasTerlampaui:
            print("Pencarian melebihi batas percobaan, coba kotak awal lain.")
            continue
        if rute is None:
            if tutup:
                print(f"Closed tour tidak ditemukan dalam batas percobaan ({percobaan}).")
            else:
                print(f"Tidak ada open tour dari kotak itu (percobaan: {percobaan}).")
            continue

        print(f"Berhasil! Percobaan: {percobaan}")
        print("\nPapan (nomor = urutan kunjungan):")
        cetak_papan(n, papan)
        print("\nRute:")
        cetak_rute(n, rute)
        akhir = notasi(n, *rute[-1])
        if tutup:
            print(f"\nKotak akhir {akhir} menyerang kotak awal {notasi(n, *rute[0])}.")
        print("Validasi:", "LULUS" if validasi(n, rute, tutup) else "GAGAL")
        if input("Animasikan rute di terminal? (y/n): ").strip().lower() == "y":
            animasi_terminal(n, rute)
        if input("Simpan gambar rute (.svg)? (y/n): ").strip().lower() == "y":
            nama = f"tour_{n}x{n}_{'closed' if tutup else 'open'}.svg"
            simpan_gambar(n, rute, tutup, nama)
            print("Tersimpan:", nama)
            if input("Buka gambar di browser? (y/n): ").strip().lower() == "y":
                webbrowser.open("file://" + os.path.abspath(nama))


if __name__ == "__main__":
    main()