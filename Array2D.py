mahasiswa = [
    ["10121001", "Asep"],
    ["10121002", "Budi"],
    ["10121003", "Cecep"]
]

nilai = [
    ["10121001", 50, 70, 40, 80],
    ["10121002", 78, 78, 80, 65],
    ["10121003", 57, 88, 67, 69]
]

print("=== DAFTAR MAHASISWA ===")
for mhs in mahasiswa:
    print("NIM:", mhs[0], "| Nama:", mhs[1])

print("\n=== DAFTAR NILAI ===")
print("NIM\t\tMK1\tMK2\tMK3\tMK4")
for n in nilai:
    print(n[0], "\t", n[1], "\t", n[2], "\t", n[3], "\t", n[4])

nama_terpintar = ""
rata_tertinggi = 0

for i in range(len(nilai)):
    rata = (nilai[i][1] + nilai[i][2] + nilai[i][3] + nilai[i][4]) / 4
    if rata > rata_tertinggi:
        rata_tertinggi = rata
        nama_terpintar = mahasiswa[i][1]

rata_mk1 = (nilai[0][1] + nilai[1][1] + nilai[2][1]) / 3
rata_mk2 = (nilai[0][2] + nilai[1][2] + nilai[2][2]) / 3
rata_mk3 = (nilai[0][3] + nilai[1][3] + nilai[2][3]) / 3
rata_mk4 = (nilai[0][4] + nilai[1][4] + nilai[2][4]) / 3

mk_terkecil = "MK1"
rata_terkecil = rata_mk1

if rata_mk2 < rata_terkecil:
    rata_terkecil = rata_mk2
    mk_terkecil = "MK2"

if rata_mk3 < rata_terkecil:
    rata_terkecil = rata_mk3
    mk_terkecil = "MK3"

if rata_mk4 < rata_terkecil:
    rata_terkecil = rata_mk4
    mk_terkecil = "MK4"

print("\n=== HASIL KESELURUHAN ===")
print("Mahasiswa Terpintar :", nama_terpintar, "(Nilai :", round(rata_tertinggi, 2), ")")
print("Mata Kuliah Nilai Terkecil :", mk_terkecil, "(Nilai :", round(rata_terkecil, 2), ")")    