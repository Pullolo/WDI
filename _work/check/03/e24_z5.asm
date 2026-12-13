   mov  bx, dx
   and  dx, 0x7FFF
   xor  bx, 0x8000
   or   dx, bx
   printReg dx
   printReg ax
