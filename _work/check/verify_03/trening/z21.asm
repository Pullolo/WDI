     mov ax, 1234
     mov bx, 10
     mov cx, 0
pet: mov dx, 0
     div bx
     add cx, dx
     cmp ax, 0
     jne pet
     printReg cx
