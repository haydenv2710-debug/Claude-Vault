import re,sys
KW={'and','break','do','else','elseif','end','false','for','function','if','in','local','nil','not','or','repeat','return','then','true','until','while'}
TOK=re.compile(r'''(?P<ws>\s+)|(?P<cm>--\[(?P<ce>=*)\[.*?\](?P=ce)\]|--[^\n]*)|(?P<ls>\[(?P<le>=*)\[.*?\](?P=le)\])|(?P<str>'(?:\\.|[^'\\\n])*'|"(?:\\.|[^"\\\n])*")|(?P<bt>`(?:\\.|[^`\\])*`)|(?P<num>0[xX][0-9a-fA-F_]+|0[bB][01_]+|(?:\d[\d_]*\.?[\d_]*|\.\d[\d_]*)(?:[eE][+-]?\d+)?)|(?P<name>[A-Za-z_]\w*)|(?P<op>\.\.\.|\.\.=|//=|==|~=|<=|>=|\.\.|//|::|->|\+=|-=|\*=|/=|%=|\^=|[-+*/%^#&<>=(){}\[\];:,.?|~])''',re.S)
def lex(s):
    out=[];p=0
    while p<len(s):
        m=TOK.match(s,p)
        if not m: raise SyntaxError('lex error near %r'%s[p:p+30])
        p=m.end();k=m.lastgroup
        if k in('ws','cm'):continue
        if k in('ce','le'):k='cm'
        t=m.group(0)
        if m.group('ls') is not None:k='ls'
        elif m.group('str') is not None:k='str'
        elif m.group('bt') is not None:k='bt'
        elif m.group('num') is not None:k='num'
        elif m.group('name') is not None:k='kw' if t in KW else 'name'
        else:k='op'
        out.append((k,t))
    out.append(('eof',''));return out
class P:
    def __init__(s,toks):s.t=toks;s.i=0;s.loops=[];s.n=0
    def pk(s,o=0):return s.t[min(s.i+o,len(s.t)-1)]
    def nx(s):x=s.t[s.i];s.i+=1;return x
    def is_(s,txt,o=0):
        k,t=s.pk(o);return t==txt and k in('kw','op','name')
    def acc(s,txt):
        if s.is_(txt):s.i+=1;return True
        return False
    def exp(s,txt):
        if not s.acc(txt):raise SyntaxError('expected %s got %r near token %d'%(txt,s.pk(),s.i))
    def nm(s):
        k,t=s.nx()
        if k not in('name','kw'):raise SyntaxError('name expected got %r'%t)
        return t
    # ---- types
    def skip_bal(s,o,c):
        d=0
        while True:
            k,t=s.nx()
            if k=='eof':raise SyntaxError('unbalanced')
            if k=='op' and t==o:d+=1
            elif k=='op' and t==c:
                d-=1
                if d==0:return
    def skip_type(s):
        s.acc('|') ;s.type_atom()
        while True:
            if s.is_('|') or s.is_('&'):s.i+=1;s.type_atom()
            elif s.is_('?'):s.i+=1
            else:break
    def type_atom(s):
        k,t=s.pk()
        if k=='op' and t=='{':s.skip_bal('{','}')
        elif k=='op' and t=='(':
            s.skip_bal('(',')')
            if s.is_('->'):s.i+=1;s.skip_type()
        elif k in('str',) or (k=='kw' and t in('nil','true','false')):s.i+=1
        elif k=='op' and t=='<':
            s.skip_bal('<','>')
            if s.is_('('):s.type_atom()
        elif k in('name','kw'):
            s.i+=1
            while s.is_('.') :s.i+=1;s.nm()
            if t=='typeof' and s.is_('('):s.skip_bal('(',')')
            elif s.is_('<'):s.skip_bal('<','>')
        elif k=='op' and t=='...':s.i+=1;s.type_atom()
        else:raise SyntaxError('bad type at %r'%(s.pk(),))
        while s.is_('?'):s.i+=1
    # ---- statements
    def block(s,ends):
        out=[]
        while True:
            k,t=s.pk()
            if k=='eof' or (k=='kw' and t in ends):break
            st=s.stmt()
            if st:out.append(st)
            s.acc(';')
        return '\n'.join(out)
    def stmt(s):
        k,t=s.pk()
        if k=='kw':
            if t=='local':
                s.i+=1
                if s.acc('function'):
                    name=s.nm()
                    if s.is_('<'):s.skip_bal('<','>')
                    return 'local function %s%s end'%(name,s.fbody())
                names=[]
                while True:
                    names.append(s.nm())
                    if s.acc(':'):s.skip_type()
                    if not s.acc(','):break
                if s.acc('='):return 'local %s = %s'%(', '.join(names),s.explist())
                return 'local '+', '.join(names)
            if t=='function':
                s.i+=1;name=s.nm()
                while s.is_('.') or s.is_(':'):
                    name+=s.nx()[1]+s.nm()
                if s.is_('<'):s.skip_bal('<','>')
                return 'function %s%s end'%(name,s.fbody())
            if t=='if':
                s.i+=1;r='if %s then\n%s'%(s.expr(),(s.exp('then'),s.block({'elseif','else','end'}))[1])
                while s.acc('elseif'):
                    c=s.expr();s.exp('then');r+='\nelseif %s then\n%s'%(c,s.block({'elseif','else','end'}))
                if s.acc('else'):r+='\nelse\n'+s.block({'end'})
                s.exp('end');return r+'\nend'
            if t=='while':
                s.i+=1;c=s.expr();s.exp('do');return s.loop('while %s do'%c,{'end'},True)
            if t=='for':
                s.i+=1;n1=s.nm()
                if s.acc('='):
                    a=s.expr();s.exp(',');b=s.expr();c=''
                    if s.acc(','):c=', '+s.expr()
                    s.exp('do');return s.loop('for %s = %s, %s%s do'%(n1,a,b,c),{'end'},True)
                names=[n1]
                while s.acc(','):names.append(s.nm())
                s.exp('in');e=s.expr();s.exp('do')
                return s.loop('for %s in __iter(%s) do'%(', '.join(names),e),{'end'},True)
            if t=='repeat':
                s.i+=1;lab=s.newlab();s.loops.append([lab,False]);b=s.block({'until'});s.exp('until');c=s.expr();l=s.loops.pop()
                if l[1]:b='do\n%s\nend ::%s::'%(b,lab)  # locals in until-cond not supported with continue
                return 'repeat\n%s\nuntil %s'%(b,c)
            if t=='do':
                s.i+=1;b=s.block({'end'});s.exp('end');return 'do\n%s\nend'%b
            if t=='return':
                s.i+=1;k2,t2=s.pk()
                if k2=='eof' or (k2=='kw' and t2 in('end','else','elseif','until')) or t2==';':return 'do return end' if False else 'return'
                return 'return '+s.explist()
            if t=='break':s.i+=1;return 'break'
        if k=='name':
            if t=='continue' and s.loops and not (s.pk(1)[1] in('=','.','(',':',',','[')):
                s.i+=1;s.loops[-1][1]=True;return 'goto '+s.loops[-1][0]
            if t=='type' and s.pk(1)[0]=='name' and s.pk(2)[1] in('=','<'):
                s.i+=1;s.nm()
                if s.is_('<'):s.skip_bal('<','>')
                s.exp('=');s.skip_type();return ''
            if t=='export' and s.is_('type',1):
                s.i+=2;s.nm()
                if s.is_('<'):s.skip_bal('<','>')
                s.exp('=');s.skip_type();return ''
        # expression statement / assignment
        lhs=[s.suffixed()[0]]
        if s.pk()[1] in('+=','-=','*=','/=','%=','^=','//=','..=') and s.pk()[0]=='op':
            op=s.nx()[1][:-1];r=s.expr();return '%s = %s %s (%s)'%(lhs[0],lhs[0],op,r)
        if s.is_('=') or s.is_(','):
            while s.acc(','):lhs.append(s.suffixed()[0])
            s.exp('=');return '%s = %s'%(', '.join(lhs),s.explist())
        return lhs[0]
    def newlab(s):s.n+=1;return '__cont%d'%s.n
    def loop(s,head,ends,_):
        lab=s.newlab();s.loops.append([lab,False]);b=s.block(ends);s.exp('end');l=s.loops.pop()
        if l[1]:b+='\n::%s::'%lab
        return '%s\n%s\nend'%(head,b)
    def fbody(s):
        s.exp('(');ps=[]
        while not s.is_(')'):
            if s.acc('...'):ps.append('...')
            else:ps.append(s.nm())
            if s.acc(':'):s.skip_type()
            if not s.acc(','):break
        s.exp(')')
        if s.acc(':'):s.skip_type()
        saved=s.loops;s.loops=[];b=s.block({'end'});s.exp('end');s.loops=saved
        return '(%s)\n%s\n'%(', '.join(ps),b)
    # ---- expressions
    def explist(s):
        r=[s.expr()]
        while s.acc(','):r.append(s.expr())
        return ', '.join(r)
    BIN={'+','-','*','/','//','%','^','..','==','~=','<','>','<=','>=','and','or'}
    def expr(s):
        r=s.unary()
        while True:
            k,t=s.pk()
            if t in s.BIN and k in('op','kw'):s.i+=1;r+=' %s %s'%(t,s.unary())
            else:return r
    def unary(s):
        k,t=s.pk()
        if (k=='kw' and t=='not') or (k=='op' and t in('-','#')):
            s.i+=1;return ('not ' if t=='not' else t+' ' if t=='-' else '#')+s.unary()
        return s.simple()
    def simple(s):
        k,t=s.pk()
        if k=='num':
            s.i+=1;t=t.replace('_','')
            if t[:2] in('0b','0B'):t=str(int(t[2:],2))
            r=t
        elif k in('str','ls'):s.i+=1;r=t
        elif k=='bt':s.i+=1;r=s.interp(t[1:-1])
        elif k=='kw' and t in('nil','true','false'):s.i+=1;r=t
        elif k=='op' and t=='...':s.i+=1;r='...'
        elif k=='op' and t=='{':r=s.table()
        elif k=='kw' and t=='function':s.i+=1;r='function%s end'%s.fbody()
        elif k=='kw' and t=='if':
            s.i+=1;c=s.expr();s.exp('then');a=s.expr();r='if %s then return %s '%(c,a)
            while s.acc('elseif'):
                c=s.expr();s.exp('then');a=s.expr();r+='elseif %s then return %s '%(c,a)
            s.exp('else');b=s.expr();r='(function() %selse return %s end end)()'%(r,b)
        else:r=s.suffixed()[0]
        while s.is_('::'):s.i+=1;s.skip_type()
        return r
    def interp(s,body):
        parts=[];buf='';i=0
        while i<len(body):
            c=body[i]
            if c=='\\' and i+1<len(body):
                if body[i+1] in '{`':buf+=body[i+1];i+=2;continue
                buf+=body[i:i+2];i+=2;continue
            if c=='{':
                d=1;j=i+1
                while d:
                    d+= (body[j]=='{')-(body[j]=='}');j+=1
                sub=P(lex(body[i+1:j-1]));parts.append('"%s"'%buf.replace('"','\\"').replace('\n','\\n'));buf=''
                parts.append('tostring(%s)'%sub.expr());i=j;continue
            buf+=c;i+=1
        parts.append('"%s"'%buf.replace('"','\\"').replace('\n','\\n'))
        return '('+' .. '.join(parts)+')'
    def table(s):
        s.exp('{');f=[]
        while not s.is_('}'):
            k,t=s.pk()
            if k in('name',) and s.is_('=',1) and s.pk(1)[1]=='=':
                s.i+=2;f.append('%s = %s'%(t,s.expr()))
            elif k=='op' and t=='[':
                s.i+=1;a=s.expr();s.exp(']');s.exp('=');f.append('[%s] = %s'%(a,s.expr()))
            else:f.append(s.expr())
            if not (s.acc(',') or s.acc(';')):break
        s.exp('}');return '{'+', '.join(f)+'}'
    def args(s):
        k,t=s.pk()
        if k=='op' and t=='(':
            s.i+=1;a=[]
            while not s.is_(')'):
                a.append(s.expr())
                if not s.acc(','):break
            s.exp(')');return '(%s)'%', '.join(a)
        if k=='op' and t=='{':return s.table()
        if k in('str','ls'):s.i+=1;return t
        raise SyntaxError('bad call args %r'%(s.pk(),))
    def suffixed(s):
        k,t=s.pk()
        if k=='op' and t=='(':s.i+=1;r='('+s.expr()+')';s.exp(')')
        elif k=='name' or k=='kw':
            if k=='kw':raise SyntaxError('unexpected keyword %s at token %d'%(t,s.i))
            s.i+=1;r=t
        else:raise SyntaxError('unexpected %r at token %d'%(s.pk(),s.i))
        call=False
        while True:
            k,t=s.pk()
            if k=='op' and t=='.' :
                s.i+=1;r+='.'+s.nm();call=False
            elif k=='op' and t=='[':
                s.i+=1;a=s.expr();s.exp(']');r+='[%s]'%a;call=False
            elif k=='op' and t==':' and s.pk(1)[0] in('name','kw') and (s.pk(2)[1] in('(','{') or s.pk(2)[0] in('str','ls')):
                s.i+=1;n=s.nm();r+=':%s%s'%(n,s.args());call=True
            elif (k=='op' and t in('(','{')) or k in('str','ls'):
                r+=s.args();call=True
            else:return r,call
def convert(src):
    return P(lex(src)).block(set())+'\n'
if __name__=='__main__':
    import json,os
    S=json.load(open('./scripts.json'));os.makedirs('./lua',exist_ok=True);bad=0
    for i,(k,(c,src)) in enumerate(sorted(S.items())):
        try:out=convert(src)
        except Exception as e:
            bad+=1;print('FAIL',k,e);continue
        open('./lua/%s.lua'%k.replace('/','__'),'w').write(out)
    print('failed',bad,'of',len(S))
