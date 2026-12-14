whi: cmp ax, bx
     je  fin
     jle els
     sub ax, bx ; mov ax, 5
     call od
     mov ax, 2
     mov bx, 2
     jmp whi
els: sub bx, ax ; mov bx, 5
 od: call whi
     mov ax, 3
     mov bx, 3
     jmp whi
fin: printReg ax
     printReg bx
     return0
