# 🔍 Hidden Item Game

Program command-line untuk menemukan kemungkinan lokasi item tersembunyi di dalam grid berisi obstacle.

---

## 📋 Deskripsi

Program ini mensimulasikan pencarian item tersembunyi di dalam grid 2D. Pemain dimulai dari posisi `X`, lalu bergerak mengikuti urutan navigasi tertentu (Atas → Kanan → Bawah). Program akan menghitung dan menampilkan semua kemungkinan titik lokasi item berdasarkan langkah yang dimasukkan.

---

## 🗺️ Layout Grid

```
########
#......#
#.###..#
#...#.##
#X#....#
########
```

| Simbol | Keterangan |
|--------|------------|
| `#`    | Obstacle (penghalang, tidak bisa dilewati) |
| `.`    | Clear path (jalur yang bisa dilewati) |
| `X`    | Posisi awal pemain |
| `$`    | Kemungkinan lokasi item tersembunyi |

---

## ⚙️ Cara Kerja

Program meminta 3 input dari pengguna:

| Input | Arah         | Keterangan                        |
|-------|--------------|-----------------------------------|
| **A** | Atas (North) | Jumlah langkah ke atas            |
| **B** | Kanan (East) | Jumlah langkah ke kanan           |
| **C** | Bawah (South)| Jumlah langkah ke bawah           |

Urutan navigasi: `Start → Naik A langkah → Kanan B langkah → Turun C langkah`

> ⚠️ Jika di tengah perjalanan ada obstacle (`#`), gerakan berhenti di sel terakhir yang valid.

---

## 🖥️ Cara Menjalankan (Windows)

### 1. Install Python
- Buka browser, pergi ke [python.org/downloads](https://python.org/downloads)
- Klik **Download Python**
- Saat instalasi, **centang "Add Python to PATH"**
- Klik Install

### 2. Download File
- Download file `hidden_item_game.py` ke komputer
- Simpan di folder yang mudah dicari (contoh: **Desktop**)

### 3. Buka Command Prompt
- Tekan **Win + R** → ketik `cmd` → Enter

### 4. Masuk ke Folder File
```
cd Desktop
```

### 5. Jalankan Program
```
python hidden_item_game.py
```

### 6. Masukkan Nilai A, B, C
```
A (langkah ke Atas/North)  : 1
B (langkah ke Kanan/East)  : 2
C (langkah ke Bawah/South) : 1
```

---

## 📤 Contoh Output

```
=============================================
       🔍  HIDDEN ITEM FINDER  🔍
=============================================

  ── GRID AWAL ──
  ########
  #......#
  #.###..#
  #...#.##
  #X#....#
  ########

  Masukkan parameter navigasi:
  A (langkah ke Atas/North)  : 1
  B (langkah ke Kanan/East)  : 2
  C (langkah ke Bawah/South) : 1

  Rute: Start((4, 1)) → Naik 1 → Kanan 2 → Turun 1

  ── KEMUNGKINAN LOKASI ITEM ──
  [1] Baris 4, Kolom 3  →  (row=4, col=3)

  ── GRID + LOKASI ITEM ($) ──
  ########
  #......#
  #.###..#
  #...#.##
  #X#$...#
  ########

=============================================
```

---

## 📁 Struktur File

```
├── hidden_item_game.py   # Program utama
└── README.md             # Dokumentasi ini
```

---

## 🔧 Persyaratan

- Python 3.x
- Tidak memerlukan library tambahan (semua menggunakan built-in Python)

---

## 👨‍💻 Catatan Teknis

- Grid disimpan sebagai `dict {(row, col): char}` untuk fleksibilitas
- Navigasi dilakukan **step-by-step** (bukan lompat langsung ke tujuan)
- Hasil lokasi disimpan dalam `set()` untuk menghindari duplikasi koordinat
- Tampilan menggunakan **ANSI color code** tanpa library tambahan
