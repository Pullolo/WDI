    mov cx, 3
    mov ax, sp
l:  call m
m:  sub cx, 1
    jg  l
    sub ax, sp
    printReg ax
