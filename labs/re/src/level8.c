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
static unsigned int h(const unsigned char *p, size_t n) {
    unsigned int x = 0x811c9dc5u;
    for (size_t i = 0; i < n; i++) { x ^= p[i]; x *= 0x01000193u; }
    return x;
}
static const unsigned int table[] = { 0x6322e9d5u, 0x3249ac22u, 0x8729de46u, 0x463643e6u, 0x0d44f4b5u, 0x4936489fu, 0x3251fae7u, 0x10202895u, 0x964a498eu, 0xa00bf08du, 0x724593b4u, 0x43430b20u };
int main(void) {
    char buf[64];
    if (!read_line(buf, sizeof buf)) return 1;
    size_t n = strlen(buf);
    if (n != 2 * (sizeof table / sizeof table[0])) { puts("Wrong."); return 0; }
    for (size_t i = 0; i < n; i += 2)
        if (h((const unsigned char *)buf + i, 2) != table[i / 2]) { puts("Wrong."); return 0; }
    printf("Correct! flag: LAB{%s}\n", buf);
    return 0;
}
