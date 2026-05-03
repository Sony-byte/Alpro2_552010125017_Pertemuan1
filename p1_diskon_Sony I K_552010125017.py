# Program IPO Diskon
# Sony Iman Kurnia
# 27 - Maret - 2026

# Input
total_belanja = float(input("Masukkan total belanja: Rp "))

# Process
if total_belanja >= 500000:
    diskon = 0.10
elif total_belanja >= 250000:
    diskon = 0.05
else:
    diskon = 0

nilai_diskon = total_belanja * diskon
total_bayar = total_belanja - nilai_diskon

# Output
print("Diskon: Rp", nilai_diskon)
print("Total yang harus dibayar: Rp", total_bayar)