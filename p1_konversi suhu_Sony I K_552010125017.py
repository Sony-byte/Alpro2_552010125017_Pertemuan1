# konversi suhu
# Sony Iman Kurnia
# 27 - Maret - 2026


try:
    c = float(input("Masukkan suhu dalam Celcius: "))

    fahrenheit = (9/5 * c) + 32
    kelvin = c + 273.15

    print(f"Fahrenheit: {fahrenheit:.2f}")
    print(f"Kelvin: {kelvin:.2f}")

except ValueError:
    print("Input harus berupa angka!")