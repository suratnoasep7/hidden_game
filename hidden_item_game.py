"""
TASK 2: HIDDEN ITEM GAME
Logika: pemain mulai dari posisi X, bergerak Up A langkah, Right B langkah, Down C langkah.
Program mencari semua titik yang mungkin menjadi lokasi item tersembunyi.
"""

# ============================================================
# KONFIGURASI GRID
# ============================================================

RAW_GRID = [
    "########",
    "#......#",
    "#.###..#",
    "#...#.##",
    "#X#....#",
    "########",
]

OBSTACLE = '#'
PATH     = '.'
PLAYER   = 'X'
ITEM_SYM = '$'


# ============================================================
# PARSING GRID
# ============================================================

def parse_grid(raw):
    """Ubah list string menjadi dict {(row, col): char} dan cari posisi pemain."""
    cells = {}
    start = None
    for r, baris in enumerate(raw):
        for c, ch in enumerate(baris):
            cells[(r, c)] = ch
            if ch == PLAYER:
                start = (r, c)
    return cells, start


# ============================================================
# NAVIGASI
# ============================================================

def is_walkable(cells, pos):
    """Sebuah sel bisa diinjak jika bukan obstacle dan ada di grid."""
    return cells.get(pos, OBSTACLE) != OBSTACLE


def gerak_ke_arah(cells, titik_awal, arah, langkah):
    """
    Bergerak dari titik_awal sebanyak `langkah` ke `arah`.
    Arah: 'U' (atas/north), 'R' (kanan/east), 'D' (bawah/south).
    Kembalikan semua posisi akhir yang valid (tidak menabrak obstacle).
    """
    DELTA = {'U': (-1, 0), 'R': (0, 1), 'D': (1, 0)}
    dr, dc = DELTA[arah]

    hasil = set()
    r, c = titik_awal
    for _ in range(langkah):
        r_baru, c_baru = r + dr, c + dc
        if not is_walkable(cells, (r_baru, c_baru)):
            break  # terhalang obstacle, berhenti
        r, c = r_baru, c_baru
    else:
        # berhasil menyelesaikan semua langkah tanpa halangan
        hasil.add((r, c))

    return hasil


def cari_lokasi_item(cells, start, A, B, C):
    """
    Navigasi: Up A → Right B → Down C
    Kembalikan set koordinat yang mungkin menjadi lokasi item.
    """
    # Tahap 1: Up A langkah dari start
    setelah_naik = gerak_ke_arah(cells, start, 'U', A)

    # Tahap 2: Right B langkah dari setiap titik setelah naik
    setelah_kanan = set()
    for titik in setelah_naik:
        setelah_kanan |= gerak_ke_arah(cells, titik, 'R', B)

    # Tahap 3: Down C langkah dari setiap titik setelah kanan
    lokasi_final = set()
    for titik in setelah_kanan:
        lokasi_final |= gerak_ke_arah(cells, titik, 'D', C)

    return lokasi_final


# ============================================================
# TAMPILAN
# ============================================================

def tampilkan_grid(cells, lokasi_item=None, judul="GRID"):
    """Cetak grid ke terminal dengan warna ANSI sederhana."""
    # Cari dimensi grid
    baris_max = max(r for r, c in cells) + 1
    kolom_max = max(c for r, c in cells) + 1

    WARNA = {
        OBSTACLE : "\033[90m",   # abu-abu gelap
        PATH     : "\033[37m",   # putih redup
        PLAYER   : "\033[92m",   # hijau terang
        ITEM_SYM : "\033[93m",   # kuning terang
    }
    RESET = "\033[0m"

    print(f"\n  ── {judul} ──")
    for r in range(baris_max):
        baris_str = "  "
        for c in range(kolom_max):
            ch = cells.get((r, c), ' ')
            if lokasi_item and (r, c) in lokasi_item and ch != PLAYER:
                ch_tampil = ITEM_SYM
                baris_str += WARNA[ITEM_SYM] + ch_tampil + RESET
            else:
                warna = WARNA.get(ch, "")
                baris_str += warna + ch + RESET
        print(baris_str)
    print()


def cetak_koordinat(lokasi_item):
    """Cetak daftar koordinat yang mungkin ditempati item."""
    print("  ── KEMUNGKINAN LOKASI ITEM ──")
    if not lokasi_item:
        print("  (tidak ada jalur yang valid ditemukan)")
    else:
        for idx, (r, c) in enumerate(sorted(lokasi_item), 1):
            print(f"  [{idx}] Baris {r}, Kolom {c}  →  (row={r}, col={c})")
    print()


# ============================================================
# INPUT PENGGUNA
# ============================================================

def minta_angka(pesan, min_val=0):
    while True:
        try:
            val = int(input(pesan))
            if val >= min_val:
                return val
            print(f"  ⚠  Masukkan angka ≥ {min_val}.")
        except ValueError:
            print("  ⚠  Hanya angka bulat yang diterima.")


# ============================================================
# PROGRAM UTAMA
# ============================================================

def main():
    print("\n" + "=" * 45)
    print("       🔍  HIDDEN ITEM FINDER  🔍")
    print("=" * 45)

    cells, start = parse_grid(RAW_GRID)

    if start is None:
        print("  ERROR: Posisi pemain (X) tidak ditemukan di grid!")
        return

    # Tampilkan grid awal
    tampilkan_grid(cells, judul="GRID AWAL")

    print("  Masukkan parameter navigasi:")
    A = minta_angka("  A (langkah ke Atas/North)  : ", min_val=0)
    B = minta_angka("  B (langkah ke Kanan/East)  : ", min_val=0)
    C = minta_angka("  C (langkah ke Bawah/South) : ", min_val=0)

    print(f"\n  Rute: Start({start}) → Naik {A} → Kanan {B} → Turun {C}")

    lokasi_item = cari_lokasi_item(cells, start, A, B, C)

    cetak_koordinat(lokasi_item)

    # Bonus: tampilkan grid dengan marker $
    tampilkan_grid(cells, lokasi_item=lokasi_item, judul="GRID + LOKASI ITEM ($)")

    print("=" * 45 + "\n")


if __name__ == "__main__":
    main()
