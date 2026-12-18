import json,re
def normalize(text):
    pos=0
    args=[]
    result=[]
    while pos<len(text):
        gap=re.match(r'\s*',text[pos:])[0]
        pos+=len(gap)
        if args and gap.count('\n')>=2:
            result.append(args)
            args=[]
        if pos==len(text):break
        if args and '\n' not in gap:raise ValueError('Use one argument per line')
        value,pos=json.JSONDecoder().raw_decode(text,pos)
        args.append(value)
    if args:result.append(args)
    return ''.join(json.dumps(case,allow_nan=False)+'\n' for case in result).encode()

def rust_input(data):
    """Encode JSON for the standard-library-only Rust reader."""
    def encode(x):
        if x is None: return 'N'
        if isinstance(x,str): return 'S'+x.encode().hex()
        if isinstance(x,list): return ' '.join(['A'+str(len(x)),*map(encode,x)])
        if isinstance(x,dict):
            return ' '.join(['M'+str(len(x)),*(encode(k)+' '+encode(v) for k,v in x.items())])
        return 'V'+json.dumps(x,allow_nan=False)
    return ''.join(encode(json.loads(line))+'\n' for line in data.splitlines()).encode()
