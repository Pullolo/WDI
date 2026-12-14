f: sub ax, cx
   pop  bx
   pop  bx
   sub  ax, 1
   ret
   printReg ax
   return0
e:
   add  ax, 5
   ret
_start:
   mov  dx, 2
mov ax, cx
   mul  dx
add ax, cx
   printReg ax
   return0
