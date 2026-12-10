#!/usr/bin/env python3
"""出題側：產生 C 原始碼（flag 先 XOR 單一位元組金鑰再存），以 -O0 編譯成 dist/crackme。
`strings` 直接看不到 flag；要看反組譯找出 XOR 金鑰與密文陣列。原始碼不發給解題者。"""
import random, subprocess, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "lib"))
from forge import make_flag, dist_dir, write_answer

TEMPLATE = r'''
#include <stdio.h>
#include <string.h>
const unsigned char enc[] = {%(arr)s};
#define KEY 0x%(key)02x
int check(const char *s) {
    size_t n = sizeof(enc);
    if (strlen(s) != n) return 0;
    for (size_t i = 0; i < n; i++)
        if (((unsigned char)s[i] ^ KEY) != enc[i]) return 0;
    return 1;
}
int main(void) {
    char buf[128];
    printf("Password: ");
    if (!fgets(buf, sizeof buf, stdin)) return 1;
    buf[strcspn(buf, "\n")] = 0;
    puts(check(buf) ? "Correct! 你輸入的就是 flag" : "Wrong.");
    return 0;
}
'''

def main():
    flag = make_flag("xorcrackme")
    key = random.randrange(1, 256)
    enc = [b ^ key for b in flag.encode()]
    d = dist_dir(Path(__file__).parent)
    src = d / ".crackme.c"            # 以 . 開頭：出題側檔案，不發給玩家
    src.write_text(TEMPLATE % {"arr": ",".join(map(str, enc)), "key": key})
    subprocess.run(["gcc", "-O0", "-o", str(d / "crackme"), str(src)], check=True)
    write_answer(d, flag)

if __name__ == "__main__":
    main()
