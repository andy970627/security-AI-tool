/* stack overflow → ret2libc 靶（模型對照：各大賽 pwn 題的 leak-libc→ROP 骨架）。
   僅限自有/隔離實驗環境。NX 開、PIE 關、無 canary。附一枚 pop rdi;ret gadget
   模擬真實目標常見的充足 gadget（否則現代精簡 binary 無此 gadget）。 */
#include <stdio.h>
#include <string.h>
#include <unistd.h>
__asm__(".global gadget\n gadget:\n pop %rdi\n ret\n");
void vuln(){ char buf[64]; puts("name?"); read(0, buf, 512); }
int main(){ setvbuf(stdout,0,2,0); setvbuf(stdin,0,2,0); vuln(); return 0; }
