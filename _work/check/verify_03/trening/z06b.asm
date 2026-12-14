         mov ax, 12
         mov bx, 9
         cmp ax, bx
         jg  wieksze
         mov cx, 1
         jmp koniec
wieksze: mov cx, 2
koniec:  printReg cx
