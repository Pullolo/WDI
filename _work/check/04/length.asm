leng: push dx    ; tmp
      push si    ; tmp
      push ax    ; param n
      push bx    ; param b
      mov  cx, 1 ; L= 1
loop: mov  si, bx
      sub  si, 1
      cmp  ax, si
      jng  pool  ; while n > b-1:
      mov  dx, 0
      div  bx    ;    n //= b
      add  cx, 1 ;    L += 1
      jmp  loop
pool: pop  bx    ; param b
      pop  ax    ; param n
      pop  si    ; tmp
      pop  dx    ; tmp
      ret
_start:
      mov  ax, 65
      mov  bx, 10
      call leng
      printReg cx
      mov  bx, 8
      call leng
      printReg cx
