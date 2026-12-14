mov  ax, sp
push bx
push bx
call f
f:  sub ax, sp
    mul bx
    printReg ax
