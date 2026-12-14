_start:
   mov  ax, 2
   call f
   printReg ax
   return0
f: push cx
   add  ax, ax
   pop  cx
   ret
