# Latihan 3 - Fibonacci Rekursif
# Nama: Yesa Ikbal Mauza
# NIM : 552010125019
# Tanggal: 17/04/2026

# Fungsi rekursif untuk menghitung Fibonacci
def fibonacci(n):
    # Base case
    if n <= 1:
        print(f"Base case: fibonacci({n}) = {n}")
        return n
    
    # Trace proses rekursi (turun)
    print(f"Memanggil fibonacci({n})")
    
    hasil = fibonacci(n - 1) + fibonacci(n - 2)
    
    # Trace saat kembali (naik)
    print(f"Kembali ke fibonacci({n}) = {hasil}")
    return hasil


while True:
    print("\n=== PROGRAM FIBONACCI REKURSIF ===")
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
        hasil = fibonacci(n)

        print("\nHasil Fibonacci:", hasil)

    except ValueError:
        print("Input harus berupa angka!")

    ulang = input("\nHitung lagi? (y/n): ").lower()
    if ulang != 'y':
        break