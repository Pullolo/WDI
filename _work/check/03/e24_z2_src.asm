f: sub  ax, sp  
   pop  bx 
   pop  bx 
   sub  ax, 1 
   ret 
   printReg ax 
   return0 
e:  
   call f 
   add  ax, 5 
   ret 
_start: 
   mov  dx, 2 
   mov  ax, sp   
   call e 
   mul  dx 
   add  ax, dx 
   printReg ax 
   return0 
