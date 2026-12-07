/* 練習題 — 僅供本機實驗環境練習。原始碼即解答來源：練習時請只用編譯後的執行檔。 */
#include <stdio.h>
#include <string.h>
#include <stdlib.h>
static int read_line(char *buf, size_t n) {
    printf("Password: ");
    fflush(stdout);
    if (!fgets(buf, (int)n, stdin)) return 0;
    buf[strcspn(buf, "\n")] = 0;
    return 1;
}
int main(void) {
    char buf[64];
    if (!read_line(buf, sizeof buf)) return 1;
    if (strcmp(buf, "r3v3rs1ng_15_r34d1ng") == 0)
        printf("Correct! flag: LAB{%s}\n", buf);
    else
        puts("Wrong.");
    return 0;
}
