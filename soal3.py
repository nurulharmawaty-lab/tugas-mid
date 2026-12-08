# Nama: nurul harmawati
# NIM: 22615053
# Mata Kuliah: Algoritma dan pemrograman

data = [
    ("Nurul", 80, 90),
    ("Tina", 75, 85),
    ("Ririn", 90, 88)
]

total = 0

print("==============================================")
print("             REKAP NILAI PRAKTIKUM")
print("==============================================")
print(f"{'Nama':<12}{'Tugas':>8}{'Kuis':>8}{'Akhir':>10}")
print("----------------------------------------------")

for nama, tugas, kuis in data:

    akhir = 0.60 * tugas + 0.40 * kuis

    total = total + akhir

    print(f"{nama:<12}{tugas:>8}{kuis:>8}{akhir:>10.2f}")

rata = total / len(data)

print("----------------------------------------------")
print(f"Rata-rata nilai kelas: {rata:.2f}")
print("==============================================")