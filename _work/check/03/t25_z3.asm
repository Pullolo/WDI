push dx
push cx
mov  ax, -17
mul  bx
push ax
mov  ax, bx
mul  bx
pop  cx
add  ax, cx
add  ax, 30
pop  cx
pop  dx
printReg ax
