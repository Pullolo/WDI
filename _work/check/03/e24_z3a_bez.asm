   push cx
   push dx
   mov  cx, 2
   div  cx
   mov  ax, dx
   pop  dx
   pop  cx
   printReg ax
