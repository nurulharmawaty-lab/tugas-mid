# Nama: Nurul Harmawati
# NIM: 22615053
# Mata Kuliah: Algoritma dan Pemrograman

peserta_awal = ["Nurul", "Budi", "Citra"]
peserta_baru = "Dinda"

# Menulis tiga peserta awal
with open("peserta_praktikum.txt", "w", encoding="utf-8") as file:
    file.write("\n".join(peserta_awal) + "\n")

# Menambahkan peserta baru
with open("peserta_praktikum.txt", "a", encoding="utf-8") as file:
    file.write(peserta_baru + "\n")

# Membaca seluruh isi file
with open("peserta_praktikum.txt", "r", encoding="utf-8") as file:
    isi = file.read()

print("================================")
print("       ARSIP PESERTA PRAKTIKUM")
print("================================")
print(isi)
print("================================")