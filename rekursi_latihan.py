# ============================================================
#   LATIHAN REKURSI - Algoritma dan Pemrograman 2
#   Pertemuan 3: Rekursi vs Iterasi
#   Ihsan Surya Ibrahim
#   Teknik Informatika
# ============================================================


# ============================================================
# SOAL A: Telusuri Call Stack - faktorial(4)
# ============================================================

def faktorial(n, kedalaman=0):
    """
    Fungsi faktorial rekursif dengan visualisasi Call Stack.
    Parameter kedalaman digunakan untuk menampilkan indentasi
    supaya kita bisa melihat tumpukan (stack) secara visual.
    """
    indent = "    " * kedalaman  # spasi untuk visualisasi kedalaman

    print(f"{indent}▶ faktorial({n}) dipanggil  [Tumpukan ke-{kedalaman + 1}]")

    # BASE CASE: jika n == 0, langsung kembalikan 1
    if n == 0:
        print(f"{indent}✅ BASE CASE tercapai! faktorial(0) = 1")
        return 1

    # RECURSIVE CASE: panggil faktorial(n-1)
    else:
        hasil = n * faktorial(n - 1, kedalaman + 1)
        print(f"{indent}◀ faktorial({n}) selesai = {hasil}  [Tumpukan ke-{kedalaman + 1} dibongkar]")
        return hasil


# ============================================================
# SOAL B: Hitung Beban Fibonacci - fibonacci(5)
# ============================================================

# Variabel global untuk menghitung total pemanggilan
jumlah_panggilan = {}

def fibonacci(n):
    """
    Fungsi fibonacci rekursif dengan penghitung pemanggilan.
    Digunakan untuk membuktikan berapa kali setiap fib(n)
    dipanggil ulang (overlapping subproblems).
    """
    # Catat setiap kali fungsi ini dipanggil
    jumlah_panggilan[n] = jumlah_panggilan.get(n, 0) + 1

    # BASE CASE: jika n <= 1, langsung kembalikan n
    if n <= 1:
        return n

    # RECURSIVE CASE: dua cabang sekaligus
    return fibonacci(n - 1) + fibonacci(n - 2)


# ============================================================
# SOAL C - Tugas 1: Deret Penjumlahan (1 + 2 + ... + n)
# ============================================================

def jumlah_deret(n):
    """
    Fungsi rekursif untuk menghitung total penjumlahan
    beruntun dari 1 sampai n.
    Contoh: jumlah_deret(4) = 1 + 2 + 3 + 4 = 10
    """
    # BASE CASE: jika n <= 1, langsung kembalikan 1
    if n <= 1:
        return 1

    # RECURSIVE CASE: n + jumlah dari (1 sampai n-1)
    return n + jumlah_deret(n - 1)


# ============================================================
# SOAL C - Tugas 2: Eksponensial (a pangkat n)
# ============================================================

def pangkat(a, n):
    """
    Fungsi rekursif untuk menghitung nilai a pangkat n.
    Contoh: pangkat(2, 4) = 2^4 = 16
    """
    # BASE CASE: apapun pangkat 0 hasilnya selalu 1
    if n == 0:
        return 1

    # RECURSIVE CASE: a dikali a pangkat (n-1)
    return a * pangkat(a, n - 1)


# ============================================================
# PROGRAM UTAMA - Menjalankan semua soal
# ============================================================

if __name__ == "__main__":

    print("=" * 60)
    print("  SOAL A: Visualisasi Call Stack - faktorial(4)")
    print("=" * 60)
    print()
    hasil_faktorial = faktorial(4)
    print()
    print(f"🎯 Hasil akhir faktorial(4) = {hasil_faktorial}")
    print(f"📊 Total tumpukan sebelum Base Case = 5 (faktorial 4,3,2,1,0)")

    print()
    print("=" * 60)
    print("  SOAL B: Hitung Beban - fibonacci(5)")
    print("=" * 60)
    print()
    hasil_fib = fibonacci(5)
    print(f"🎯 Nilai fibonacci(5) = {hasil_fib}")
    print()
    print("📊 Rincian berapa kali setiap fungsi dipanggil:")
    print()
    total = 0
    for i in sorted(jumlah_panggilan.keys(), reverse=True):
        bintang = "⭐" if jumlah_panggilan[i] > 1 else "  "
        print(f"   fib({i}) dipanggil {jumlah_panggilan[i]:2d} kali  {bintang}")
        total += jumlah_panggilan[i]
    print(f"   {'─' * 30}")
    print(f"   TOTAL pemanggilan fungsi = {total} kali")
    print()
    print("⚠️  Sub-masalah yang paling sering dihitung ulang:")
    maks = max(jumlah_panggilan, key=jumlah_panggilan.get)
    print(f"   fib({maks}) dihitung {jumlah_panggilan[maks]} kali! (overlapping subproblems)")

    print()
    print("=" * 60)
    print("  SOAL C Tugas 1: Deret Penjumlahan")
    print("=" * 60)
    print()
    for n in [1, 3, 4, 5, 10]:
        hasil = jumlah_deret(n)
        print(f"   jumlah_deret({n:2d}) = {hasil:4d}  "
              f"[cek: 1+2+...+{n} = {sum(range(1, n+1))}] ✅")

    print()
    print("=" * 60)
    print("  SOAL C Tugas 2: Eksponensial (a pangkat n)")
    print("=" * 60)
    print()
    test_cases = [(2, 4), (3, 3), (5, 2), (2, 0), (10, 1)]
    for a, n in test_cases:
        hasil = pangkat(a, n)
        print(f"   pangkat({a}, {n}) = {hasil:6d}  "
              f"[cek: {a}^{n} = {a**n}] ✅")

    print()
    print("=" * 60)
    print("  Semua soal selesai dikerjakan!")
    print("=" * 60)
