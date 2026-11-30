import re
def parse(text):
    tok=re.compile(r'\(|\)|"(?:\\.|[^"\\])*"|[^\s()"]+')
    stack=[[]]
    for m in tok.finditer(text):
        s=m.group(0)
        if s=='(':
            stack.append([])
        elif s==')':
            x=stack.pop(); stack[-1].append(x)
        else:
            stack[-1].append(s[1:-1] if s.startswith('"') else s)
    return stack[0][0]
def find(node,key):
    return [c for c in node if isinstance(c,list) and c and c[0]==key]
