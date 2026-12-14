     mov ax, sp
pet: push cx
     dec cx
     cmp cx, 0
     jg  pet
     sub ax, sp
     printReg ax
