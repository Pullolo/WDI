d:  add ax, ax
    ret
_start:
    mov ax, 3
    call d
    call d
    printReg ax
    return0
