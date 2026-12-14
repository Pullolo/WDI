   mov  dx, 7
   mov  bx, 3
   mov  ax, sp
   push bx
   push dx
   push ax
   call e
e: sub  ax, sp
   mul  bx
   add  ax, dx
   printReg ax
