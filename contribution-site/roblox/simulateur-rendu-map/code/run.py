import ctypes,json,pickle,sys
L=ctypes.CDLL('liblua5.4.so.0')
L.luaL_newstate.restype=ctypes.c_void_p
for f in('luaL_openlibs','lua_settop'):getattr(L,f).argtypes=[ctypes.c_void_p]+([ctypes.c_int] if f=='lua_settop' else [])
L.luaL_loadbufferx.argtypes=[ctypes.c_void_p,ctypes.c_char_p,ctypes.c_size_t,ctypes.c_char_p,ctypes.c_char_p]
L.lua_pcallk.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_int,ctypes.c_int,ctypes.c_void_p,ctypes.c_void_p]
L.lua_tolstring.restype=ctypes.c_char_p;L.lua_tolstring.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_void_p]
# arbre -> fichier tsv
names,props,par=pickle.load(open('./m.pkl','rb'))
def path(r):
    s=[]
    while r in names and r!=-1:s.append(props[r].get('Name',names[r]));r=par.get(r,-1)
    return '/'.join(reversed(s))
with open('./tree.tsv','w') as f:
    for r in sorted(names):
        c=names[r];fn=path(r).replace('/','__') if 'Script' in c else ''
        f.write('%d\t%d\t%s\t%s\t%s\n'%(r,par.get(r,-1),c,props[r].get('Name',c),fn))
chunk=open('./runtime.lua').read()+'''
loadTree('./tree.tsv')
local MS=game.ServerScriptService.Server.Services.MapService
local M=require(MS)
print('MapService type',type(M))
local ok,err=xpcall(function() M.build() end,debug.traceback)
print('build ok',ok,err)
dumpWorkspace('./parts.tsv')
'''
S=L.luaL_newstate();L.luaL_openlibs(S)
b=chunk.encode()
r=L.luaL_loadbufferx(S,b,len(b),b'=main',None)
if r:print('LOAD ERR',L.lua_tolstring(S,-1,None));sys.exit(1)
r=L.lua_pcallk(S,0,0,0,None,None)
if r:print('RUN ERR',L.lua_tolstring(S,-1,None).decode())
