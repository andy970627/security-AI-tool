/* VM-bytecode crackme（模型對照：Flare-On / HITCON 的自製虛擬機逆向題）。
   32 bytes 輸入經一台暫存器 VM 的位元組碼混合後，須等於內嵌 target。
   bytecode 與 target 以 8-byte magic 置於 .rodata，供解題腳本從「編譯後的 binary」碾出。 */
#include <stdio.h>
#include <string.h>
#include <stdint.h>
#define N 32
/* 位元組碼格式：每條 4 bytes = op, a, b, imm
   op: 0 LOAD in[a]->reg[0]; 1 ADD reg0+=imm; 2 XOR reg0^=reg[b];
       3 ROL reg0<<<imm; 4 ADDPREV reg0+=reg[1]; 5 STORE reg0->out[a], reg[1]=reg0;
   以 i 迴圈套用在每個輸入位元組，reg[1] 為跨位元組進位狀態。 */
const unsigned char VMPROG[] = "VMPROG__"
"\x00\x00\x00\x00" "\x02\x00\x01\x00" "\x01\x00\x00\x5a" "\x03\x00\x00\x03"
"\x04\x00\x00\x00" "\x01\x00\x00\x17" "\x03\x00\x00\x05" "\x05\x00\x00\x00";
const unsigned char VMTGT[] = "VMTGT___\x00";
unsigned char target[N];
static unsigned char rol8(unsigned char v,int s){s&=7;return (unsigned char)((v<<s)|(v>>(8-s)));}
void run(const unsigned char*in,unsigned char*out){
  const unsigned char*code=VMPROG+8; int ncode=(sizeof(VMPROG)-1-8)/4;
  unsigned char reg[4]={0,0,0,0};
  for(int i=0;i<N;i++){
    for(int c=0;c<ncode;c++){
      unsigned char op=code[c*4],a=code[c*4+1],b=code[c*4+2],imm=code[c*4+3];
      switch(op){
        case 0: reg[0]=in[i]; break;
        case 1: reg[0]=(unsigned char)(reg[0]+imm); break;
        case 2: reg[0]^=reg[b]; break;
        case 3: reg[0]=rol8(reg[0],imm); break;
        case 4: reg[0]=(unsigned char)(reg[0]+reg[1]); break;
        case 5: out[i]=reg[0]; reg[1]=reg[0]; break;
      }
    }
  }
}
int main(int argc,char**argv){
  /* 由建置時產生的 target（見 gen）載入；執行期比對 */
  extern const unsigned char TARGET_DATA[]; memcpy(target,TARGET_DATA,N);
  char buf[128];
  if(!fgets(buf,sizeof buf,stdin))return 1;
  size_t l=strlen(buf); if(l&&buf[l-1]=='\n')buf[--l]=0;
  if(l!=N){printf("長度需為 %d\n",N);return 1;}
  unsigned char out[N]; run((unsigned char*)buf,out);
  if(memcmp(out,target,N)==0) printf("Correct! flag=FLAG{%s}\n",buf);
  else printf("Wrong.\n");
  return 0;
}
