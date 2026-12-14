push dx
push cx
mov  ax, -10
mul  bx
push ax
mov  ax, bx
mul  bx
pop  cx
add  ax, cx
add  ax, 16
pop  cx
pop  dx
