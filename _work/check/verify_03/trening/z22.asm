    mov ax, bx
    cmp ax, cx
    jnl d1
    mov ax, cx
d1: cmp ax, dx
    jnl d2
    mov ax, dx
d2: printReg ax
