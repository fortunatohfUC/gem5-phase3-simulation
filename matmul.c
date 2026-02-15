#include <stdio.h>

#define N 64

int A[N][N], B[N][N], C[N][N];

int main() {
    int i, j, k;

    // Initialize matrices
    for (i = 0; i < N; i++) {
        for (j = 0; j < N; j++) {
            A[i][j] = i + j;
            B[i][j] = i * j + 1;
            C[i][j] = 0;
        }
    }

    // Matrix multiplication
    for (i = 0; i < N; i++) {
        for (j = 0; j < N; j++) {
            for (k = 0; k < N; k++) {
                C[i][j] += A[i][k] * B[k][j];
            }
        }
    }

    // Print a checksum so gem5 can verify completion
    long long checksum = 0;
    for (i = 0; i < N; i++)
        for (j = 0; j < N; j++)
            checksum += C[i][j];

    printf("Matrix multiplication complete. Checksum: %lld\n", checksum);
    return 0;
}
