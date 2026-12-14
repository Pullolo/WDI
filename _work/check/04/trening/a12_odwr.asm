_start:
   mov  ax, sp
   push bx
   call f
   add  ax, bx
   printReg ax
   return0
f: sub  ax, sp
   mul  bx
   ret
