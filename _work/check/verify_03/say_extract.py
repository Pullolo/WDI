import ast, re, sys
src = open('/home/user/WDI/_work/anim_src/03_asembler.py').read()
tree = ast.parse(src)
says = []
for node in ast.walk(tree):
    if isinstance(node, ast.Call) and getattr(node.func, 'attr', '') == 'step':
        a = node.args[0]
        says.append((node.lineno, ast.literal_eval(a)))
says.sort()
for i, (ln, s) in enumerate(says, 1):
    flag = []
    if re.search(r'\d', s): flag.append('CYFRY')
    if re.search(r'[^\w\s,.:;?!„”\-ąćęłńóśźżĄĆĘŁŃÓŚŹŻ]', s): flag.append('SYMBOL:' + ''.join(sorted(set(re.findall(r'[^\w\s,.:;?!„”\-ąćęłńóśźżĄĆĘŁŃÓŚŹŻ]', s)))))
    if re.search(r'\b[A-Z]{2,}\b', s): flag.append('SKROT:' + ','.join(re.findall(r'\b[A-Z]{2,}\b', s)))
    print(f'{i:2} L{ln}: {s}  {flag if flag else ""}')
open('says.txt','w').write('\n'.join(s for _, s in says))
