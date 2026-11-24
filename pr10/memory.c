
#include <stdio.h>
#include <stdlib.h>
#include <sys/resource.h>
#include <unistd.h>
#include <time.h>

#define SIZE (64 * 1024 * 1024)

void show_faults(struct rusage before, struct rusage after) {
    printf("Minor faults: %ld\n",
           after.ru_minflt - before.ru_minflt);

    printf("Major faults: %ld\n",
           after.ru_majflt - before.ru_majflt);
}

int main(int argc, char *argv[]) {
    int *array;
    struct rusage before, after;
    long count = SIZE / sizeof(int);
    long page_size = sysconf(_SC_PAGESIZE);

    array = malloc(SIZE);

    if (array == NULL) {
        perror("malloc");
        return 1;
    }

    printf("Memory: %d MB\n", SIZE / (1024 * 1024));
    printf("Page size: %ld bytes\n", page_size);

    getrusage(RUSAGE_SELF, &before);

    if (argc > 1 && argv[1][0] == 'r') {
        for (long i = 0; i < count; i += page_size / sizeof(int)) {
            array[i] = 1;
        }
    } else {
        for (long i = 0; i < count; i++) {
            array[i] = 1;
        }
    }

    getrusage(RUSAGE_SELF, &after);

    show_faults(before, after);

    free(array);

    return 0;
}
