      mov  ax, sp
      mov  bx, 1
      push bx
      call lab
lab:  sub  ax, sp
      printReg ax
