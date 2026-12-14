     mov ax, 0
     mov cx, 5
pet: add ax, cx
     dec cx
     cmp cx, 0
     jg  pet
