# Python tidak mendukung metode dengan nama yang sama tetapi parameter berbeda
class Example:
    def add(self, a, b):
        return a + b

    # Ini akan menggantikan metode sebelumnya
    def add(self, a, b, c):
        return a + b + c

    # Solusi Pythonic: gunakan parameter default
    def add_fleksibel(self, a, b, c=0):
        return a + b + c


obj = Example()
print("Hasil obj.add(2, 3, 4):", obj.add(2, 3, 4))

try:
    print(obj.add(2, 3))
except TypeError as e:
    print(f"Error saat memanggil obj.add(2, 3): {e}")
    print("Metode add(a, b) pertama sudah tertimpa oleh add(a, b, c).")

# Alternatif menggunakan parameter default
print("Hasil obj.add_fleksibel(2, 3):", obj.add_fleksibel(2, 3))
print("Hasil obj.add_fleksibel(2, 3, 4):", obj.add_fleksibel(2, 3, 4))
