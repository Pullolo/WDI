f:   cmp cx, 0
     jng k
     sub cx, 1
     call f
     ret
k:   sub si, sp
     ret
_start:
     mov si, sp
     call f
     printReg si
     return0
