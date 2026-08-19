#include <stdio.h>
#include <sys/types.h>
#include <sys/wait.h>
#include <unistd.h>

int main() {
    printf("Process anomaly test started\n");

    for (int i = 0; i < 10; i++) {
        pid_t pid = fork();

        if (pid == 0) {
            _exit(0);
        } else if (pid > 0) {
            waitpid(pid, NULL, 0);
        }
    }

    printf("Process anomaly test completed\n");
    return 0;
}
