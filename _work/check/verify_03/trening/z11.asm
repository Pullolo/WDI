whi: cmp ax, bx
     je  fin
     jle els
     sub ax, bx
     jmp od
els: sub bx, ax
 od: jmp whi
fin: return0
