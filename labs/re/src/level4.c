/* 練習題 — 僅供本機實驗環境練習。原始碼即解答來源：練習時請只用編譯後的執行檔。 */
#include <sys/ptrace.h>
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
static const unsigned char expected[] = { 0x77, 0x27, 0x77, 0x63, 0x70, 0x7f, 0x2a, 0x68, 0x68, 0x43, 0x7a, 0x2d, 0x6b, 0x7f, 0x4d, 0x13, 0x10, 0x40, 0x7a, 0x52, 0x17 };
static int traced(void) {
    /* 先看 TracerPid，再呼叫 PTRACE_TRACEME（成功後 TracerPid 會變成父行程） */
    FILE *f = fopen("/proc/self/status", "r");
    char line[128];
    int t = 0;
    while (f && fgets(line, sizeof line, f))
        if (strncmp(line, "TracerPid:", 10) == 0 && atoi(line + 10) != 0) t = 1;
    if (f) fclose(f);
    if (t) return 1;
    return ptrace(PTRACE_TRACEME, 0, 0, 0) == -1;
}
int main(void) {
    unsigned char k = traced() ? 0x37 : 0x13;   /* 被除錯時換成錯的金鑰 */
    char buf[64];
    if (!read_line(buf, sizeof buf)) return 1;
    size_t n = strlen(buf);
    if (n != sizeof expected) { puts("Wrong."); return 0; }
    for (size_t i = 0; i < n; i++)
        if (((unsigned char)buf[i] ^ (unsigned char)(k + i)) != expected[i]) { puts("Wrong."); return 0; }
    printf("Correct! flag: LAB{%s}\n", buf);
    return 0;
}
