f:  pop bx
    sub ax, sp
    printReg ax
    return0
_start:
    mov ax, sp
    call f
    add ax, 100
    printReg ax
    return0
