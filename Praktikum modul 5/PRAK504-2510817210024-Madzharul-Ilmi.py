def reverse(num):
    hasil = 0
    while num > 0:
        hasil = hasil * 10 + num % 10
        num //= 10
    return hasil

A, B = map(int, input().split())
A = reverse(A)
B = reverse(B)
C = A + B
print(reverse(C))