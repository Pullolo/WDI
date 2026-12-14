f:   cmp cx, 0
     jg  els
     mov si, di
     sub si, sp
     ret
els: push cx
     sub cx, 1
     call f
     pop cx
     ret
_start:
     mov cx, 4
     mov di, sp
     call f
     printReg si
     printReg cx
     return0
