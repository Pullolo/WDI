import sys
sys.path.insert(0, '/home/user/WDI/_work/tools')
from asm_sim import run
H = lambda r: {k: f'{v:04X}' for k, v in r.items() if k in ('ax','bx','cx','dx')}
ex = {
 'question_eax': ("mov ax, 1\nmov eax, 3\nprintReg ax\nreturn0", {}),
 'struktura': ("_start:\n mov dx, 258\n printReg dx\n return0", {}),
 'basic': ("mov bx, ax\nadd ax, ax\nadd ax, ax\nsub ax, bx", {'ax':3,'bx':5}),
 'krocej': ("mov bx, ax\nadd ax, ax\nadd ax, bx", {'ax':3,'bx':5}),
 'slajd58 (printReg ax)': ("mov ax, 2\nmov bx, ax\nadd ax, ax\nadd ax, bx\nprintReg ax\nprintReg dx", {}),
 'u2': ("mov ax, -17\nadd ax, 30", {}),
 'u2b': ("mov ax, 5\nsub ax, 8", {}),
 'u2c': ("mov ax, 0x7FFF\nadd ax, 1\nmov bx, 0xFFE2\nadd bx, 0x1E", {}),
 'muldiv7': ("mul ax\nmov bx, 10\ndiv bx\nmov bx, dx", {'ax':7,'bx':7,'dx':7}),
 'mul300': ("mov ax, 300\nmov bx, 300\nmul bx", {}),
 'div_dx1': ("mov ax, 17\nmov dx, 1\nmov bx, 4\ndiv bx", {}),
 'mul_neg': ("mov ax, -17\nmov bx, 15\nmul bx", {}),
 'min5_3': ("    mov ax, bx\n    cmp ax, cx\n    jng ok\n    mov ax, cx\nok: return0", {'bx':5,'cx':3}),
 'min2_3': ("    mov ax, bx\n    cmp ax, cx\n    jng ok\n    mov ax, cx\nok: return0", {'bx':2,'cx':3}),
 'petla4': ("     mov ax, 0\n     mov cx, 4\npet: add ax, cx\n     dec cx\n     cmp cx, 0\n     jg  pet", {}),
 'gcd9_6': ("whi: cmp ax, bx\n je fin\n jle els\n sub ax, bx\n jmp od\nels: sub bx, ax\nod: jmp whi\nfin: return0", {'ax':9,'bx':6}),
 'swap': ("push ax\npush bx\npop ax\npop bx", {'ax':1,'bx':2}),
 'symb15': ("add ax, 1\nmov bx, 3\nmov dx, 0\ndiv bx\nprintReg ax\nprintReg dx", {'ax':15}),
 'jg_FFFF_vs_1': ("mov ax, 0xFFFF\ncmp ax, 1\njl mniej\nmov cx, 0\njmp k\nmniej: mov cx, 1\nk: nop", {}),
 'jg_32767_vs_m1': ("mov ax, 32767\ncmp ax, -1\njg wiek\nmov cx, 0\njmp k\nwiek: mov cx, 1\nk: nop", {}),
}
for k, (src, init) in ex.items():
    o, r = run(src, init=init)
    print(f'{k:24}', o, H(r))
s = [x for x in range(65536) if run("add ax, 1\nmov bx, 3\nmov dx, 0\ndiv bx", init={'ax':x})[1]['ax']==5 and run("add ax, 1\nmov bx, 3\nmov dx, 0\ndiv bx", init={'ax':x})[1]['dx']==1]
print('symb solutions', s)
