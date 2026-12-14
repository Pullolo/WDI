     mov ax, 0
pet: add ax, cx
     dec cx
     cmp cx, 0
     jg  pet
     printReg ax
