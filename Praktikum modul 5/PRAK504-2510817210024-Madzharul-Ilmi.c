#include <stdio.h>

int reverse(int num) {
    int hasil = 0;
    while(num > 0) {
        hasil = hasil * 10 + num % 10;
        num = num / 10;
    }
    return hasil;
}

int main() {
    int A, B;
    scanf("%d %d", &A, &B);
    A = reverse(A);
    B = reverse(B);
    int C = A + B;
    printf("%d", reverse(C));
    return 0;
}