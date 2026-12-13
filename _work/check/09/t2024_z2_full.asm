   mov  dx, 8
   mov  bx, 4
   mov  ax, SP
   push ax
   call e
e: sub ax, SP
   mul bx
   add ax, dx
   printReg ax
   printReg dx
