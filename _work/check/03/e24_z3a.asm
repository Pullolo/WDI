   push cx
   push dx
   mov  cx, 2
   sub  dx, dx
   div  cx
   mov  ax, dx
   pop  dx
   pop  cx
   printReg ax
