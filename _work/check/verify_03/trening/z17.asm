     mov ax, 100
     mov cx, 0
pet: cmp ax, 7
     jl  kon
     sub ax, 7
     inc cx
     jmp pet
kon: printReg cx
     printReg ax
