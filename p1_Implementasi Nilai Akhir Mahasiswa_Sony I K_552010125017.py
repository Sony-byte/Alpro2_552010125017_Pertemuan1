# Implementasi Nilai Akhir Mahasiswa
# Sony Iman Kurnia
# 27 - Maret - 2026

try:
    tugas = float(input("Nilai Tugas: "))
    uts = float(input("Nilai UTS: "))
    uas = float(input("Nilai UAS: "))

    if 0 <= tugas <= 100 and 0 <= uts <= 100 and 0 <= uas <= 100:
        nilai_akhir = (0.3 * tugas) + (0.3 * uts) + (0.4 * uas)
        print(f"Nilai akhir: {nilai_akhir:.2f}")
    else:
        print("Input tidak valid! Nilai harus antara 0 - 100.")

except ValueError:
    print("Input harus berupa angka!")