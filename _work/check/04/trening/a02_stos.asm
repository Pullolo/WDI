mov ax, 4
mov bx, 6
mov cx, 9
push ax
push bx
push cx
pop  ax
pop  cx
push ax
pop  bx
printReg ax
printReg bx
printReg cx
