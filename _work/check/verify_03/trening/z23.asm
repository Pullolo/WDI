     mov ax, 0
     mov cx, 3
zew: mov dx, 4
wew: inc ax
     dec dx
     cmp dx, 0
     jg  wew
     dec cx
     cmp cx, 0
     jg  zew
