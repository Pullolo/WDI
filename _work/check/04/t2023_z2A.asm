(01)  f:   cmp cx, 0
(02)       jg  els
(03)       sub si, sp
(04)       ret
(05)  els: sub cx, 1
(06)       call f
(07)       mov dx, ax
(08)       add dx, bx
(09)       mov ax, bx
(10)       mov bx, dx
(11)       ret
(12)  _start:
(13)       mov cx, 5
(14)       mov ax, 1
(15)       mov bx, 1
(16)       mov si, sp
(17)       call f
(18)       printReg si
