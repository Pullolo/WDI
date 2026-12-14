push cx
push dx
mov  cx, 16
mov  dx, 0
div  cx
mov  ax, dx
pop  dx
pop  cx
