a:  call b
    ret
b:  call c
    ret
c:  mov si, ax
    sub si, sp
    ret
_start:
    mov ax, sp
    call a
    printReg si
    return0
