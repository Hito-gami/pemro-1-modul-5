def Biodata(TahunLahir, Nama, Asal):
    Tahun_sekarang = 2020
    Umur = Tahun_sekarang - TahunLahir
    
    print(f"Perkenalkan Nama Saya : {Nama}")
    print(f"Umur Saya : {Umur}")
    print(f"Saya Adalah Angkatan : {Tahun_sekarang}")
    print(f"Asal Saya Dari : {Asal}")

TahunLahir = int(input())
Nama = input()
Asal = input()
Biodata(TahunLahir, Nama, Asal)