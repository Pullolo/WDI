f:   cmp  cx, 0
     jg   els
     mov  ax, si
     sub  ax, sp
     ret
els: push cx
     dec  cx
     call f
     pop  cx
     ret
_start:
     mov  cx, 3
     mov  si, sp
     call f
     printReg ax
     printReg cx
