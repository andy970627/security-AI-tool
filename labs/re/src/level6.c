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
#define N 12
static const int coef[N][N] = {
    { 6, 6, -1, 3, -5, -1, 0, -1, -8, -6, -6, 9 },
    { -4, -6, -9, -2, 2, -6, 7, -9, 3, 3, -7, -4 },
    { -7, 7, 6, -4, -9, 1, 6, 1, 3, -5, -7, -8 },
    { 9, -1, 9, 8, -2, 9, 1, -7, -5, 0, -7, 3 },
    { 0, -5, -5, 3, -6, 6, -8, 5, -4, 1, 8, 8 },
    { -5, -8, -4, -5, 8, -8, 3, -5, -4, -3, 8, -1 },
    { 7, 1, 9, 2, -9, -1, 2, 4, -5, 3, 5, 9 },
    { -8, -8, 1, -4, -8, -6, -2, 0, 8, 7, -1, 6 },
    { 3, 6, 3, -4, 3, -8, 6, -2, -9, -7, -3, 9 },
    { -5, -9, 4, 7, 2, -2, 2, 1, -4, -6, 7, 1 },
    { -8, 2, -1, -1, 1, 1, -1, 1, -7, 0, 3, -8 },
    { -8, -7, -5, 1, -6, -7, 5, -6, 4, -7, 3, 9 }
};
static const int rhs[N] = { 149, -2241, -1353, 2889, 241, -2823, 2889, -785, -420, -288, -2581, -1467 };
int main(void) {
    char buf[64];
    if (!read_line(buf, sizeof buf)) return 1;
    if (strlen(buf) != N) { puts("Wrong."); return 0; }
    for (int r = 0; r < N; r++) {
        int s = 0;
        for (int j = 0; j < N; j++) s += coef[r][j] * (unsigned char)buf[j];
        if (s != rhs[r]) { puts("Wrong."); return 0; }
    }
    printf("Correct! flag: LAB{%s}\n", buf);
    return 0;
}
