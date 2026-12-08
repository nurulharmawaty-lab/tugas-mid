# Nama: AGUNG
# NIM: ISI_NIM_KAMU
# Mata Kuliah: Algoritma dan Pemrograman

print("================================")
print("     KARTU PESERTA PRAKTIKUM")
print("================================")

nama = input("Masukkan nama : ")
nim = input("Masukkan NIM  : ")
kelas = input("Masukkan kelas: ")

nama = nama.strip().title()
kelas = kelas.strip().upper()

kode = kelas + "-" + nim[-3:]

print("\n========== HASIL KARTU ==========")
print(f"{'Nama':<15}: {nama}")
print(f"{'NIM':<15}: {nim}")
print(f"{'Kelas':<15}: {kelas}")
print(f"{'Kode Peserta':<15}: {kode}")
print("================================")