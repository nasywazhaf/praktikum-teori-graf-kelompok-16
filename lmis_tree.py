import random

CONTOH = [4, 1, 13, 7, 0, 2, 8, 11, 3] # contoh dari slide
BATAS_TREE = 5000 # batas jumlah node tree


class TreeTerlaluBesar(Exception):
    pass

class Node:
    def __init__(self, value, index):
        self.value = value # nilai angka
        self.index = index # posisi pada deret (-1 untuk root)
        self.children = [] # daftar anak

def lebih_besar(a, b, ketat):
    # Syarat naik: a > b (ketat) atau a >= b (tidak ketat)
    return a > b if ketat else a >= b


def build_tree(data, node, start, ketat, hitung):
    # Bangun tree rekursif; anak hanya dari elemen SETELAH induk
    for i in range(start, len(data)):
        if lebih_besar(data[i], node.value, ketat):
            hitung[0] += 1
            if hitung[0] > BATAS_TREE:
                raise TreeTerlaluBesar()
            anak = Node(data[i], i)
            node.children.append(anak)
            build_tree(data, anak, i + 1, ketat, hitung)


def find_longest(node, path, best):
    # DFS: telusuri semua path root -> daun, simpan yang terpanjang
    if node.index != -1: # root tidak dicatat
        path.append(node.value)

    if not node.children: # daun = ujung satu path
        if len(path) > best["length"]:
            best["length"] = len(path)
            best["paths"] = [path.copy()]
        elif len(path) == best["length"] and path not in best["paths"]:
            best["paths"].append(path.copy()) # hindari solusi kembar

    for anak in node.children:
        find_longest(anak, path, best)

    if node.index != -1: # backtrack
        path.pop()


def print_tree(node, prefix=""):
    # Cetak tree berbentuk teks
    for i, anak in enumerate(node.children):
        terakhir = (i == len(node.children) - 1)
        print(prefix + ("└── " if terakhir else "├── ") + str(anak.value))
        print_tree(anak, prefix + ("    " if terakhir else "│   "))


def lmis_dp(data, ketat):
    # Verifikasi silang: Dynamic Programming
    n = len(data)
    panjang = [1] * n
    for i in range(n):
        for j in range(i):
            if lebih_besar(data[i], data[j], ketat):
                panjang[i] = max(panjang[i], panjang[j] + 1)
    return max(panjang)


def baca_input(teks):
    # Ubah teks 'a, b c' menjadi list bilangan bulat (ValueError jika salah)
    return [int(x) for x in teks.replace(",", " ").split()]


def proses(data, ketat):
    print("Deret input :", data)
    root = Node(float("-inf"), -1)
    hitung = [0]
    try:
        build_tree(data, root, 0, ketat, hitung)
    except TreeTerlaluBesar:
        print(f"Tree melebihi {BATAS_TREE} node, tidak dibangun.")
        print("Panjang LMIS (DP saja):", lmis_dp(data, ketat), "\n")
        return

    print("Jumlah node pada tree:", hitung[0])
    if hitung[0] <= 80:
        if input("Tampilkan tree? (y/n): ").strip().lower() == "y":
            print("(root)")
            print_tree(root)

    best = {"length": 0, "paths": []}
    find_longest(root, [], best)

    print("\nPanjang LMIS :", best["length"])
    print("Jumlah solusi:", len(best["paths"]))
    for n, p in enumerate(best["paths"], 1):
        print(f"  Solusi {n}: {p}")

    cek = lmis_dp(data, ketat)
    status = "cocok" if cek == best["length"] else "TIDAK cocok"
    print(f"Verifikasi DP: {cek} ({status})\n")


def main():
    ketat = True
    print("=== Largest Monotonically Increasing Subsequence (Tree) ===")
    while True:
        mode = "ketat (>)" if ketat else "tidak ketat (>=)"
        print(f"Mode naik sekarang: {mode}")
        print("1. Ketik deret sendiri")
        print("2. Pakai contoh slide")
        print("3. Deret acak")
        print("4. Ganti mode ketat / tidak ketat")
        print("5. Keluar")
        pilih = input("Pilih (1-5): ").strip()

        if pilih == "1":
            try:
                data = baca_input(input("Deret (pisah spasi/koma): "))
            except ValueError:
                print("Input tidak valid, gunakan bilangan bulat saja.\n")
                continue
            if not data:
                print("Deret tidak boleh kosong.\n")
                continue
            proses(data, ketat)
        elif pilih == "2":
            proses(CONTOH, ketat)
        elif pilih == "3":
            data = [random.randint(0, 20) for _ in range(8)]
            proses(data, ketat)
        elif pilih == "4":
            ketat = not ketat
            print()
        elif pilih == "5":
            print("Terima kasih!")
            break
        else:
            print("Pilihan tidak dikenal.\n")


if __name__ == "__main__":
    main()
