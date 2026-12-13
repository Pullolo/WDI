whi: cmp ax, bx
     je  fin    ; while (ax != bx){
     jle els    ;    if (ax > bx){
     sub ax, bx ;       ax -= bx;
     jmp od     ;    }else{
els: sub bx, ax ;       bx -= ax; }
 od: jmp whi    ; }
fin: printReg ax
     return0
