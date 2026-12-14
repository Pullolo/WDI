f:  add  ax, 3
    ret
g:  call f
    add  ax, ax
    call f
    ret
_start:
    mov  ax, 2
    call g
    call f
    printReg ax
