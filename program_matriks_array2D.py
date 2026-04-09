# Program Operasi Array 2 Dimensi (Matriks)

def input_matriks(baris, kolom, nama):
    print(f"\nMasukkan elemen matriks {nama}:")
    matriks = []
    for i in range(baris):
        baris_data = []
        for j in range(kolom):
            nilai = int(input(f"{nama}[{i+1}][{j+1}] = "))
            baris_data.append(nilai)
        matriks.append(baris_data)
    return matriks


def tampilkan_matriks(matriks, judul="Matriks"):
    print(f"\n{judul}:")
    for baris in matriks:
        for elemen in baris:
            print(f"{elemen:5}", end="")
        print()


def tambah_matriks(A, B):
    hasil = []
    for i in range(len(A)):
        baris_hasil = []
        for j in range(len(A[0])):
            baris_hasil.append(A[i][j] + B[i][j])
        hasil.append(baris_hasil)
    return hasil


def kurang_matriks(A, B):
    hasil = []
    for i in range(len(A)):
        baris_hasil = []
        for j in range(len(A[0])):
            baris_hasil.append(A[i][j] - B[i][j])
        hasil.append(baris_hasil)
    return hasil


def kali_matriks(A, B):
    hasil = []
    for i in range(len(A)):
        baris_hasil = []
        for j in range(len(B[0])):
            jumlah = 0
            for k in range(len(B)):
                jumlah += A[i][k] * B[k][j]
            baris_hasil.append(jumlah)
        hasil.append(baris_hasil)
    return hasil


while True:
    print("\n===== MENU LIST =====")
    print("1. Penjumlahan")
    print("2. Pengurangan")
    print("3. Perkalian")
    print("0. Exit")

    pilihan = int(input("Input angka: "))

    if pilihan == 0:
        print("Program selesai.")
        break

    elif pilihan == 1 or pilihan == 2:
        baris = int(input("Masukkan jumlah baris: "))
        kolom = int(input("Masukkan jumlah kolom: "))

        A = input_matriks(baris, kolom, "A")
        B = input_matriks(baris, kolom, "B")

        tampilkan_matriks(A, "Matriks A")
        tampilkan_matriks(B, "Matriks B")

        if pilihan == 1:
            hasil = tambah_matriks(A, B)
            tampilkan_matriks(hasil, "Hasil Penjumlahan")

        elif pilihan == 2:
            hasil = kurang_matriks(A, B)
            tampilkan_matriks(hasil, "Hasil Pengurangan")

    elif pilihan == 3:
        baris_A = int(input("Masukkan jumlah baris matriks A: "))
        kolom_A = int(input("Masukkan jumlah kolom matriks A: "))

        baris_B = int(input("Masukkan jumlah baris matriks B: "))
        kolom_B = int(input("Masukkan jumlah kolom matriks B: "))

        if kolom_A != baris_B:
            print("Perkalian tidak bisa dilakukan!")
            print("Syarat: jumlah kolom A harus sama dengan jumlah baris B.")
        else:
            A = input_matriks(baris_A, kolom_A, "A")
            B = input_matriks(baris_B, kolom_B, "B")

            tampilkan_matriks(A, "Matriks A")
            tampilkan_matriks(B, "Matriks B")

            hasil = kali_matriks(A, B)
            tampilkan_matriks(hasil, "Hasil Perkalian")

    else:
        print("Pilihan tidak valid!")