f:  pop  cx
    pop  cx
    add  ax, 2
    ret
g:  call f
    add  ax, 4
    ret
_start:
    mov  ax, 1
    call g
    add  ax, 8
    printReg ax
