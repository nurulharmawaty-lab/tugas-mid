# Nama: Nurul Harmawati
# NIM: 22615053
# Mata Kuliah: Algoritma dan Pemrograman

antrean = ["Andi", "Budi", "Citra"]

nama_baru = "dinda"
nama_prioritas = "Nurul"

antrean.append(nama_baru)

antrean.insert(0, nama_prioritas)

dilayani = antrean.pop(0)

print("================================")
print("       ANTREAN KONSULTASI")
print("================================")

print("Mahasiswa dilayani :", dilayani)
print("Sisa antrean       :", antrean)
print("Jumlah tersisa     :", len(antrean))
print("Dua nama terdepan  :", antrean[:2])

print("================================")