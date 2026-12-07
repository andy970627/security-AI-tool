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
static unsigned char key[21];
static const unsigned char expected[] = { 0x52, 0x06, 0x5c, 0x06, 0x28, 0x0e, 0xf4, 0xe8, 0xf8, 0xcf, 0xf7, 0xa9, 0xf9, 0x94, 0xdb, 0x9d, 0xec, 0xd5, 0x89, 0xf3, 0xa9 };
__attribute__((constructor)) static void setup(void) {
    for (size_t i = 0; i < sizeof key; i++)
        key[i] = (unsigned char)(key[i] * 3 + i * 5);
}
__attribute__((constructor(101))) static void early(void) {
    memset(key, 0x21, sizeof key);
}
int main(void) {
    char buf[64];
    if (!read_line(buf, sizeof buf)) return 1;
    size_t n = strlen(buf);
    if (n != sizeof expected) { puts("Wrong."); return 0; }
    for (size_t i = 0; i < n; i++)
        if (((unsigned char)buf[i] ^ key[i]) != expected[i]) { puts("Wrong."); return 0; }
    printf("Correct! flag: LAB{%s}\n", buf);
    return 0;
}
