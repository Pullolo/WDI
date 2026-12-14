     mov ax, 1
     mov cx, 0
pet: add ax, ax
     inc cx
     cmp ax, 1000
     jl  pet
     printReg ax
     printReg cx
