mov ax, 1
mov bx, 2
mov cx, 3
push ax
push bx
push cx
pop  bx
pop  ax
pop  cx
printReg ax
printReg bx
printReg cx
