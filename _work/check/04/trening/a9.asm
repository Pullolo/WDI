s:   push ax
     push bx
     mov  ax, 1
     mov  bx, 1
     add  cx, ax
     pop  ax
     pop  bx
     ret
_start:
     mov  ax, 3
     mov  bx, 8
     mov  cx, 0
     call s
     sub  ax, bx
     printReg ax
     printReg cx
     return0
