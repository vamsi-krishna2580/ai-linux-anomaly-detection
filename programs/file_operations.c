#include <stdio.h>

int main() {
    FILE *fp = fopen("sample.txt", "w");

    if (fp == NULL) {
        return 1;
    }

    fprintf(fp, "Linux system call anomaly detection project\n");
    fclose(fp);

    fp = fopen("sample.txt", "r");

    if (fp == NULL) {
        return 1;
    }

    char buffer[256];

    while (fgets(buffer, sizeof(buffer), fp) != NULL) {
        printf("%s", buffer);
    }

    fclose(fp);

    return 0;
}
