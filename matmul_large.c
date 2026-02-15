#include <stdio.h>

#define N 256

int A[N][N], B[N][N], C[N][N];

int main() {
    int i, j, k;

    for (i = 0; i < N; i++) {
        for (j = 0; j < N; j++) {
            A[i][j] = i + j;
            B[i][j] = i * j + 1;
            C[i][j] = 0;
        }
    }

    for (i = 0; i < N; i++) {
        for (j = 0; j < N; j++) {
            for (k = 0; k < N; k++) {
                C[i][j] += A[i][k] * B[k][j];
            }
        }
    }

    long long checksum = 0;
    for (i = 0; i < N; i++)
        for (j = 0; j < N; j++)
            checksum += C[i][j];

    printf("Matrix multiply %dx%d complete. Checksum: %lld\n", N, N, checksum);
    return 0;
}
