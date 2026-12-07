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
static const unsigned char key[] = "k3y";
static const unsigned char enc[] = { 0x13, 0x03, 0x0b, 0x34, 0x58, 0x4a, 0x12, 0x40, 0x26, 0x07, 0x00, 0x4d, 0x00, 0x6c, 0x48, 0x05, 0x6c, 0x1d, 0x5f, 0x47, 0x4d };
int main(void) {
    char buf[64];
    if (!read_line(buf, sizeof buf)) return 1;
    size_t n = strlen(buf);
    if (n != sizeof enc) { puts("Wrong."); return 0; }
    for (size_t i = 0; i < n; i++)
        if (((unsigned char)buf[i] ^ key[i % 3]) != enc[i]) { puts("Wrong."); return 0; }
    printf("Correct! flag: LAB{%s}\n", buf);
    return 0;
}
