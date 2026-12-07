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
static unsigned char rol8(unsigned char x, int r) {
    r %= 8;
    return r ? (unsigned char)((x << r) | (x >> (8 - r))) : x;
}
static const unsigned char expected[] = { 0x28, 0x34, 0x50, 0x10, 0x53, 0x90, 0x38, 0xe8, 0xfc, 0x1d, 0xcc, 0xa9, 0x76, 0x60, 0x3f, 0xb7, 0xbe };
static int check(const char *s) {
    size_t n = strlen(s);
    if (n != sizeof expected) return 0;
    for (size_t i = 0; i < n; i++) {
        unsigned char t = (unsigned char)(s[i] + i * 7);
        t = rol8(t, (int)(i % 8));
        t ^= 0x5a;
        if (t != expected[i]) return 0;
    }
    return 1;
}
int main(void) {
    char buf[64];
    if (!read_line(buf, sizeof buf)) return 1;
    if (check(buf)) printf("Correct! flag: LAB{%s}\n", buf);
    else puts("Wrong.");
    return 0;
}
