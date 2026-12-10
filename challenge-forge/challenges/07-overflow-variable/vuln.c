// 07-overflow-variable：原始碼公開給玩家（picoCTF buffer overflow 入門題的慣例：給碼、讓人專心理解記憶體）。
// 僅供本機實驗環境練習。
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

struct account {
    char name[32];
    unsigned int role;   // 0 = guest；0x1337c0de = admin
};

static void win(void) {
    char flag[128] = {0};
    FILE *f = fopen("flag.txt", "r");
    if (!f) { puts("flag.txt not found in the current directory."); exit(1); }
    fgets(flag, sizeof flag, f);
    printf("Welcome admin! %s", flag);
    exit(0);
}

int main(void) {
    struct account acct;
    acct.role = 0;
    setvbuf(stdout, NULL, _IONBF, 0);
    printf("Name: ");
    if (!fgets(acct.name, 64, stdin)) return 1;   // BUG：緩衝區只有 32，卻讀 64
    printf("role = 0x%08x\n", acct.role);
    if (acct.role == 0x1337c0de) win();
    puts("Guests are not allowed.");
    return 0;
}
