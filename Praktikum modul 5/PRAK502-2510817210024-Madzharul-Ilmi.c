#include <stdio.h>
#include <math.h>

int hitung(int nilai1, int nilai2){
    static int sx = 0, sy = 0;
    static int first_called = 0;

    if (!first_called) {
        sx = nilai1;
        sy = nilai2;
        first_called = 1;
        return 0;
    } else {
        int dx = sx - nilai1;
        if (dx < 0) dx = -dx;
        int dy = sy - nilai2;
        if (dy < 0) dy = -dy;
        return dx + dy;
    }
}

int mutlak(int angka){
    return (angka < 0) ? -angka : angka;
}

int main()
{
    int a,b,c,d;
    scanf("%d", &a);
    scanf("%d", &b);
    scanf("%d", &c);
    scanf("%d", &d);

    int hasil = hitung(a,b) + hitung(c,d);
    printf("%d",mutlak(hasil));

    return 0;
}