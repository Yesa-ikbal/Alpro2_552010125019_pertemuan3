# Latihan 2 - Jumlah 1 sampai n (Rekursif)
# Nama: Yesa Ikbal Mauza
# NIM : 552010125019
# Tanggal: 17/04/2026

# Fungsi rekursif untuk menghitung jumlah 1 sampai n
def jumlah_rekursif(n):
    # Base case
    if n == 1:
        print("Base case: jumlah(1) = 1")
        return 1
    
    # Trace proses rekursi (turun)
    print(f"Memanggil jumlah({n})")
    
    hasil = n + jumlah_rekursif(n - 1)
    
    # Trace saat kembali (naik)
    print(f"Kembali ke jumlah({n}) = {hasil}")
    return hasil


while True:
    print("\n=== PROGRAM JUMLAH REKURSIF ===")
    print("Nama : Yesa Ikbal Mauza")
    print("NIM  : 552010125019")
    print("Tanggal : 17/04/2026\n")

    try:
        n = int(input("Masukkan nilai n: "))

        # Validasi input
        if n <= 0:
            print("Input harus lebih dari 0!")
            continue

        print("\nProses Rekursi:")
        hasil = jumlah_rekursif(n)

        print("\nHasil Jumlah:", hasil)

    except ValueError:
        print("Input harus berupa angka!")

    ulang = input("\nHitung lagi? (y/n): ").lower()
    if ulang != 'y':
        break