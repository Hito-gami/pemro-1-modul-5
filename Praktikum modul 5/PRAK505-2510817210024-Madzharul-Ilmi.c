#include <stdio.h>

void Biodata(int TahunLahir, char Nama[], char Asal[]) {
    int tahun_sekarang = 2020;
    int umur = tahun_sekarang - TahunLahir;

    printf("Perkenalkan Nama Saya : %s\n", Nama);
    printf("Umur Saya : %d\n", umur);
    printf("Saya Adalah Angkatan : %d\n", tahun_sekarang);
    printf("Asal Saya Dari : %s\n", Asal);
}

int main() {
    int TahunLahir;
    char Nama[20], Asal [20];
    scanf("%d", &TahunLahir);
    scanf("%s", Nama);
    scanf("%s", Asal);
    Biodata(TahunLahir, Nama, Asal);
    return 0;
}