# Latihan 1 - Faktorial Iteratif
# Nama: Yesa Ikbal Mauza
# NIM : 552010125019
# Tanggal: 17/04/2026

# Fungsi iteratif untuk menghitung faktorial
def faktorial_iteratif(n):
    hasil = 1
    
    # Perulangan untuk menghitung faktorial
    for i in range(1, n + 1):
        hasil *= i
    
    return hasil


while True:
    print("\n=== PROGRAM FAKTORIAL ITERATIF ===")
    print("Nama : Yesa Ikbal Mauza")
    print("NIM  : 552010125019")
    print("Tanggal : 17/04/2026\n")

    try:
        n = int(input("Masukkan nilai n: "))

        # Validasi input
        if n < 0:
            print("Input tidak boleh negatif!")
            continue

        print("\nHasil (Iteratif):", faktorial_iteratif(n))

    except ValueError:
        print("Input harus berupa angka!")

    ulang = input("\nHitung lagi? (y/n): ").lower()
    if ulang != 'y':
        break