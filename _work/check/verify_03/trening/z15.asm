     mov cx, 0
pet: add cx, 1
     sub ax, 3
     cmp ax, 0
     jg  pet
     printReg cx
