# Latihan 1 - Faktorial Rekursif
# Nama: Yesa Ikbal Mauza
# NIM : 552010125019
# Tanggal: 17/04/2026

# Fungsi rekursif untuk menghitung faktorial
def faktorial_rekursif(n):
    # Base case
    if n == 0:
        print("Base case: faktorial(0) = 1")
        return 1
    
    # Trace proses rekursi (turun)
    print(f"Memanggil faktorial({n})")
    
    hasil = n * faktorial_rekursif(n - 1)
    
    # Trace saat kembali (naik)
    print(f"Kembali ke faktorial({n}) = {hasil}")
    return hasil


while True:
    print("\n=== PROGRAM FAKTORIAL REKURSIF ===")
    print("Nama : Yesa Ikbal Mauza")
    print("NIM  : 552010125019")
    print("Tanggal : 17/04/2026\n")

    try:
        n = int(input("Masukkan nilai n: "))

        # Validasi input
        if n < 0:
            print("Input tidak boleh negatif!")
            continue

        print("\nProses Rekursi:")
        hasil = faktorial_rekursif(n)

        print("\nHasil (Rekursif):", hasil)

    except ValueError:
        print("Input harus berupa angka!")

    ulang = input("\nHitung lagi? (y/n): ").lower()
    if ulang != 'y':
        break    