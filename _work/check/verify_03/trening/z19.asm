push dx
push cx
mov  ax, -9
mul  bx
push ax
mov  ax, bx
mul  bx
pop  cx
add  ax, cx
add  ax, 20
pop  cx
pop  dx
