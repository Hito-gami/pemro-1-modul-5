def hitung(nilai1, nilai2):
    
    if not hasattr(hitung, "first_called"):
        hitung.sx = nilai1
        hitung.sy = nilai2
        hitung.first_called = True
        return 0
    dx = hitung.sx - nilai1
    if dx < 0:
        dx = -dx
    dy = hitung.sy - nilai2
    if dy < 0:
        dy = -dy
    return dx + dy

def mutlak(angka):
    return angka if angka >= 0 else -angka

a, b, c, d = map(int, input().split())

Hasil = hitung(a, b) + hitung(c, d)
print(mutlak(Hasil))