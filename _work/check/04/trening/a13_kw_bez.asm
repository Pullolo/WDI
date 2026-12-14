kw:  mul  ax
     ret
_start:
     mov  ax, 3
     mov  dx, 7
     call kw
     add  ax, dx
     call kw
     printReg ax
