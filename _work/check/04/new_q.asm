mov ax, 3
mov bx, 5
push bx
mov  bx, ax
add  ax, ax
add  ax, ax
sub  ax, bx
pop  bx
printReg ax
printReg bx
