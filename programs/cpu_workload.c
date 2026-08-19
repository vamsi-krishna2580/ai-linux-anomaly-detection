#include <stdio.h>

int main() {
    volatile unsigned long long sum = 0;

    for (unsigned long long i = 0; i < 100000000ULL; i++) {
        sum += i;
    }

    printf("Computation completed: %llu\n", sum);

    return 0;
}
