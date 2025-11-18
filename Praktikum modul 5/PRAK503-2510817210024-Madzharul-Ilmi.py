def maksimal (a, b):
    if b > a:
        return b
    else:
        return a
    
def minimal (a, b):
    if b < a:
        return b
    else:
        return a
    
bilangan = int(input())
nilai_list = list(map(int, input().split()))
batas = 0
maks = -100000
minim = 100000

idx = 0
while batas < bilangan:
    if idx < len(nilai_list):
        angka = nilai_list[idx]
        idx += 1
    else:
        try:
            more = list(map(int, input().split()))
        except EOFError:
            more = []
        if not more:
            break
        nilai_list.extend(more)
        angka = nilai_list[idx]
        idx += 1

    maks = maksimal(maks, angka)
    minim = minimal(minim, angka)
    batas += 1

print(maks, minim)