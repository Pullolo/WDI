  f:   cmp cx, 0
       jg  els
       sub si, sp
       ret
  els: sub cx, 1
       call f
       mov dx, ax
       add dx, bx
       mov ax, bx
       mov bx, dx
       ret
  _start:
       mov cx, 4
       mov ax, 1
       mov bx, 1
       mov si, sp
       call f
       printReg si
printReg ax
