mov ax, 5
mov bx, 9
push ax
push bx
pop cx
pop dx
push cx
printReg cx
printReg dx
printReg sp
