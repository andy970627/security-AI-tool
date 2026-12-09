#include <stdio.h>
#include <string.h>
#include <stdint.h>
#define N 32
static unsigned char rol8(unsigned char v,int s){s&=7;return (unsigned char)((v<<s)|(v>>(8-s)));}
const unsigned char VMPROG[]="VMPROG__"
"\x00\x00\x00\x00" "\x02\x00\x01\x00" "\x01\x00\x00\x5a" "\x03\x00\x00\x03"
"\x04\x00\x00\x00" "\x01\x00\x00\x17" "\x03\x00\x00\x05" "\x05\x00\x00\x00";
void run(const unsigned char*in,unsigned char*out){const unsigned char*code=VMPROG+8;int ncode=(sizeof(VMPROG)-1-8)/4;unsigned char reg[4]={0,0,0,0};for(int i=0;i<N;i++){for(int c=0;c<ncode;c++){unsigned char op=code[c*4],a=code[c*4+1],b=code[c*4+2],imm=code[c*4+3];switch(op){case 0:reg[0]=in[i];break;case 1:reg[0]+=imm;break;case 2:reg[0]^=reg[b];break;case 3:reg[0]=rol8(reg[0],imm);break;case 4:reg[0]+=reg[1];break;case 5:out[i]=reg[0];reg[1]=reg[0];break;}}}}
int main(){const char*flag="vm_r3v3rs1ng_1s_just_emul4t10n!!";unsigned char out[N];run((const unsigned char*)flag,out);printf("#include <stdint.h>\nconst unsigned char TARGET_DATA[%d]={",N);for(int i=0;i<N;i++)printf("%d,",out[i]);printf("};\n");return strlen(flag)==N?0:2;}
