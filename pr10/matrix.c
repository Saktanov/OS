
#include <stdio.h>
#include <time.h>

#define N 4096

static int matrix[N][N];

int main() {
    clock_t start, end;
    long long sum = 0;

    start = clock();

    for (int i = 0; i < N; i++) {
        for (int j = 0; j < N; j++) {
            matrix[i][j] = i + j;
        }
    }

    end = clock();

    printf("Row traversal: %.3f seconds\n",
           (double)(end - start) / CLOCKS_PER_SEC);

    start = clock();

    for (int j = 0; j < N; j++) {
        for (int i = 0; i < N; i++) {
            sum += matrix[i][j];
        }
    }

    end = clock();

    printf("Column traversal: %.3f seconds\n",
           (double)(end - start) / CLOCKS_PER_SEC);

    printf("Sum: %lld\n", sum);

    return 0;
}
