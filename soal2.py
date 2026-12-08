# Nama: nurul harmawati
# NIM: 22615053
# Mata Kuliah: Algoritma dan Pemrograman

produk = ("konektor", 25000)

jumlah = int(input("Masukkan jumlah pembelian: "))

nama, harga = produk

subtotal = harga * jumlah

if subtotal >= 150000:
    diskon = 0.10 * subtotal
else:
    diskon = 0

bayar = subtotal - diskon

print("\n========== NOTA PEMBELIAN ==========")
print(f"{'Nama Paket':<18}: {nama}")
print(f"{'Jumlah':<18}: {jumlah:>10}")
print(f"{'Harga':<18}: Rp{harga:>12,.2f}")
print(f"{'Subtotal':<18}: Rp{subtotal:>12,.2f}")
print(f"{'Diskon':<18}: Rp{diskon:>12,.2f}")
print(f"{'Bayar':<18}: Rp{bayar:>12,.2f}")
print("====================================")