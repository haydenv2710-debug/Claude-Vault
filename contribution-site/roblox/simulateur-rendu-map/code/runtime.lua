local floor,sqrt,sin,cos,abs=math.floor,math.sqrt,math.sin,math.cos,math.abs
function __iter(a,b,c) if type(a)=='table' then return pairs(a) end return a,b,c end
-- Stub universel
local Stub={} Stub.__index=function(t,k) return t end Stub.__call=function(t,...) return t end
Stub.__newindex=function() end Stub.__tostring=function() return 'Stub' end
Stub.__concat=function(a,b) return tostring(a)..tostring(b) end
function newStub() return setmetatable({},Stub) end
-- Vector3
local V3={} local V3m={}
local function nv(x,y,z) return setmetatable({X=x,Y=y,Z=z},V3) end
V3.__index=function(t,k)
  if k=='Magnitude' then return sqrt(t.X*t.X+t.Y*t.Y+t.Z*t.Z)
  elseif k=='Unit' then local m=sqrt(t.X*t.X+t.Y*t.Y+t.Z*t.Z) if m==0 then return nv(0,0,0) end return nv(t.X/m,t.Y/m,t.Z/m) end
  return V3m[k] end
function V3m.Dot(a,b) return a.X*b.X+a.Y*b.Y+a.Z*b.Z end
function V3m.Cross(a,b) return nv(a.Y*b.Z-a.Z*b.Y,a.Z*b.X-a.X*b.Z,a.X*b.Y-a.Y*b.X) end
function V3m.Lerp(a,b,t) return nv(a.X+(b.X-a.X)*t,a.Y+(b.Y-a.Y)*t,a.Z+(b.Z-a.Z)*t) end
function V3m.Max(a,b) return nv(math.max(a.X,b.X),math.max(a.Y,b.Y),math.max(a.Z,b.Z)) end
function V3m.Min(a,b) return nv(math.min(a.X,b.X),math.min(a.Y,b.Y),math.min(a.Z,b.Z)) end
function V3m.Abs(a) return nv(abs(a.X),abs(a.Y),abs(a.Z)) end
function V3m.Floor(a) return nv(floor(a.X),floor(a.Y),floor(a.Z)) end
function V3m.FuzzyEq(a,b,e) e=e or 1e-5 return abs(a.X-b.X)<=e and abs(a.Y-b.Y)<=e and abs(a.Z-b.Z)<=e end
function V3m.Angle(a,b) local d=a.Unit:Dot(b.Unit) return math.acos(math.max(-1,math.min(1,d))) end
V3.__add=function(a,b) return nv(a.X+b.X,a.Y+b.Y,a.Z+b.Z) end
V3.__sub=function(a,b) return nv(a.X-b.X,a.Y-b.Y,a.Z-b.Z) end
V3.__unm=function(a) return nv(-a.X,-a.Y,-a.Z) end
V3.__mul=function(a,b) if type(a)=='number' then return nv(a*b.X,a*b.Y,a*b.Z) elseif type(b)=='number' then return nv(a.X*b,a.Y*b,a.Z*b) end return nv(a.X*b.X,a.Y*b.Y,a.Z*b.Z) end
V3.__div=function(a,b) if type(b)=='number' then return nv(a.X/b,a.Y/b,a.Z/b) end return nv(a.X/b.X,a.Y/b.Y,a.Z/b.Z) end
V3.__eq=function(a,b) return a.X==b.X and a.Y==b.Y and a.Z==b.Z end
V3.__tostring=function(a) return a.X..', '..a.Y..', '..a.Z end
Vector3={new=function(x,y,z) return nv(x or 0,y or 0,z or 0) end,zero=nv(0,0,0),one=nv(1,1,1),xAxis=nv(1,0,0),yAxis=nv(0,1,0),zAxis=nv(0,0,1)}
local V2={} V2.__index=function(t,k) if k=='Magnitude' then return sqrt(t.X*t.X+t.Y*t.Y) end end
Vector2={new=function(x,y) return setmetatable({X=x or 0,Y=y or 0},V2) end}
-- Color3
local C3={} local C3m={}
local function nc(r,g,b) return setmetatable({R=r,G=g,B=b},C3) end
C3.__index=C3m
function C3m.Lerp(a,b,t) return nc(a.R+(b.R-a.R)*t,a.G+(b.G-a.G)*t,a.B+(b.B-a.B)*t) end
function C3m.ToHSV(c) local mx,mn=math.max(c.R,c.G,c.B),math.min(c.R,c.G,c.B) local d=mx-mn local h=0
  if d>0 then if mx==c.R then h=((c.G-c.B)/d)%6 elseif mx==c.G then h=(c.B-c.R)/d+2 else h=(c.R-c.G)/d+4 end h=h/6 end
  return h,(mx==0 and 0 or d/mx),mx end
C3.__eq=function(a,b) return a.R==b.R and a.G==b.G and a.B==b.B end
Color3={new=function(r,g,b) return nc(r or 0,g or 0,b or 0) end,fromRGB=function(r,g,b) return nc((r or 0)/255,(g or 0)/255,(b or 0)/255) end,
 fromHSV=function(h,s,v) h=(h%1)*6 local i=floor(h) local f=h-i local p,q,t=v*(1-s),v*(1-s*f),v*(1-s*(1-f))
  local r={{v,t,p},{q,v,p},{p,v,t},{p,q,v},{t,p,v},{v,p,q}} local x=r[i%6+1] return nc(x[1],x[2],x[3]) end}
-- CFrame (m[1..3]=pos, m[4..12]=rot row-major)
local CF={} local CFm={}
local function ncf(m) return setmetatable(m,CF) end
local function rotm(ax,a)
  local c,s=cos(a),sin(a)
  if ax=='x' then return {1,0,0, 0,c,-s, 0,s,c} elseif ax=='y' then return {c,0,s, 0,1,0, -s,0,c} else return {c,-s,0, s,c,0, 0,0,1} end end
local function mm(a,b) local r={} for i=0,2 do for j=0,2 do r[i*3+j+1]=a[i*3+1]*b[j+1]+a[i*3+2]*b[j+4]+a[i*3+3]*b[j+7] end end return r end
local function fromRot(x,y,z,r) return ncf({x,y,z,r[1],r[2],r[3],r[4],r[5],r[6],r[7],r[8],r[9]}) end
local function cfmul(a,b)
  if getmetatable(b)==V3 then
    return nv(a[1]+a[4]*b.X+a[5]*b.Y+a[6]*b.Z,a[2]+a[7]*b.X+a[8]*b.Y+a[9]*b.Z,a[3]+a[10]*b.X+a[11]*b.Y+a[12]*b.Z) end
  local ra={a[4],a[5],a[6],a[7],a[8],a[9],a[10],a[11],a[12]} local rb={b[4],b[5],b[6],b[7],b[8],b[9],b[10],b[11],b[12]}
  local r=mm(ra,rb)
  return fromRot(a[1]+a[4]*b[1]+a[5]*b[2]+a[6]*b[3],a[2]+a[7]*b[1]+a[8]*b[2]+a[9]*b[3],a[3]+a[10]*b[1]+a[11]*b[2]+a[12]*b[3],r) end
CF.__mul=cfmul
CF.__add=function(a,v) local m={table.unpack(a)} m[1]=m[1]+v.X m[2]=m[2]+v.Y m[3]=m[3]+v.Z return ncf(m) end
CF.__sub=function(a,v) local m={table.unpack(a)} m[1]=m[1]-v.X m[2]=m[2]-v.Y m[3]=m[3]-v.Z return ncf(m) end
CF.__eq=function(a,b) for i=1,12 do if a[i]~=b[i] then return false end end return true end
function CFm.Inverse(a)
  local r={a[4],a[7],a[10],a[5],a[8],a[11],a[6],a[9],a[12]}
  return fromRot(-(r[1]*a[1]+r[2]*a[2]+r[3]*a[3]),-(r[4]*a[1]+r[5]*a[2]+r[6]*a[3]),-(r[7]*a[1]+r[8]*a[2]+r[9]*a[3]),r) end
function CFm.ToWorldSpace(a,b) return cfmul(a,b) end
function CFm.ToObjectSpace(a,b) return cfmul(CFm.Inverse(a),b) end
function CFm.PointToWorldSpace(a,v) return cfmul(a,v) end
function CFm.PointToObjectSpace(a,v) return cfmul(CFm.Inverse(a),v) end
function CFm.VectorToWorldSpace(a,v) return nv(a[4]*v.X+a[5]*v.Y+a[6]*v.Z,a[7]*v.X+a[8]*v.Y+a[9]*v.Z,a[10]*v.X+a[11]*v.Y+a[12]*v.Z) end
function CFm.VectorToObjectSpace(a,v) return nv(a[4]*v.X+a[7]*v.Y+a[10]*v.Z,a[5]*v.X+a[8]*v.Y+a[11]*v.Z,a[6]*v.X+a[9]*v.Y+a[12]*v.Z) end
function CFm.GetComponents(a) return table.unpack(a) end
function CFm.Lerp(a,b,t)
  local m={} for i=1,12 do m[i]=a[i]+(b[i]-a[i])*t end
  local x=nv(m[4],m[7],m[10]).Unit local y0=nv(m[5],m[8],m[11]) local z=x:Cross(y0).Unit local y=z:Cross(x)
  return ncf({m[1],m[2],m[3],x.X,y.X,z.X,x.Y,y.Y,z.Y,x.Z,y.Z,z.Z}) end
function CFm.ToEulerAnglesXYZ(a) local sy=math.max(-1,math.min(1,a[6])) local y=math.asin(sy) -- approx XYZ
  return math.atan(-a[9],a[12]),y,math.atan(-a[5],a[4]) end
CFm.ToOrientation=function(a) local x=math.asin(-math.max(-1,math.min(1,a[9]))) return x,math.atan(a[6],a[12]),math.atan(a[7],a[8]) end
CF.__index=function(t,k)
  if k=='Position' then return nv(t[1],t[2],t[3]) elseif k=='X' then return t[1] elseif k=='Y' then return t[2] elseif k=='Z' then return t[3]
  elseif k=='RightVector' then return nv(t[4],t[7],t[10]) elseif k=='UpVector' then return nv(t[5],t[8],t[11]) elseif k=='LookVector' then return nv(-t[6],-t[9],-t[12])
  elseif k=='Rotation' then return ncf({0,0,0,t[4],t[5],t[6],t[7],t[8],t[9],t[10],t[11],t[12]}) end
  return CFm[k] end
local ID={1,0,0,0,1,0,0,0,1}
local function lookAt(p,at,up)
  up=up or nv(0,1,0) local z=(p-at).Unit
  local x=up:Cross(z) if x.Magnitude<1e-6 then x=nv(1,0,0):Cross(z) if x.Magnitude<1e-6 then x=nv(0,0,1) end end x=x.Unit
  local y=z:Cross(x)
  return ncf({p.X,p.Y,p.Z,x.X,y.X,z.X,x.Y,y.Y,z.Y,x.Z,y.Z,z.Z}) end
CFrame={}
CFrame.new=function(a,b,c,d,e,f,g,h,i,j,k,l)
  if a==nil then return fromRot(0,0,0,ID) end
  if type(a)=='table' then
    if b==nil then return fromRot(a.X,a.Y,a.Z,ID) end
    return lookAt(a,b) end
  if d==nil then return fromRot(a,b,c,ID) end
  if e==nil then return fromRot(a,b,c,ID) end
  if l~=nil then return ncf({a,b,c,d,e,f,g,h,i,j,k,l}) end
  local qx,qy,qz,qw=d,e,f,g local n=sqrt(qx*qx+qy*qy+qz*qz+qw*qw) qx,qy,qz,qw=qx/n,qy/n,qz/n,qw/n
  return ncf({a,b,c,1-2*(qy*qy+qz*qz),2*(qx*qy-qz*qw),2*(qx*qz+qy*qw),2*(qx*qy+qz*qw),1-2*(qx*qx+qz*qz),2*(qy*qz-qx*qw),2*(qx*qz-qy*qw),2*(qy*qz+qx*qw),1-2*(qx*qx+qy*qy)}) end
CFrame.identity=fromRot(0,0,0,ID)
CFrame.Angles=function(x,y,z) return fromRot(0,0,0,mm(mm(rotm('x',x or 0),rotm('y',y or 0)),rotm('z',z or 0))) end
CFrame.fromEulerAnglesXYZ=CFrame.Angles
CFrame.fromEulerAnglesYXZ=function(x,y,z) return fromRot(0,0,0,mm(mm(rotm('y',y or 0),rotm('x',x or 0)),rotm('z',z or 0))) end
CFrame.fromOrientation=CFrame.fromEulerAnglesYXZ
CFrame.lookAt=lookAt
CFrame.fromAxisAngle=function(ax,a) ax=ax.Unit local c,s=cos(a),sin(a) local t=1-c local x,y,z=ax.X,ax.Y,ax.Z
  return fromRot(0,0,0,{t*x*x+c,t*x*y-s*z,t*x*z+s*y,t*x*y+s*z,t*y*y+c,t*y*z-s*x,t*x*z-s*y,t*y*z+s*x,t*z*z+c}) end
CFrame.fromMatrix=function(p,vx,vy,vz) vz=vz or vx:Cross(vy) return ncf({p.X,p.Y,p.Z,vx.X,vy.X,vz.X,vx.Y,vy.Y,vz.Y,vx.Z,vy.Z,vz.Z}) end
-- UDim & co (stubs data)
local function rec(t) return setmetatable(t,{__index=function(_,k) return 0 end}) end
UDim={new=function(a,b) return rec({Scale=a or 0,Offset=b or 0}) end}
UDim2={new=function(a,b,c,d) return rec({X=UDim.new(a,b),Y=UDim.new(c,d)}) end,fromScale=function(a,b) return rec({X=UDim.new(a,0),Y=UDim.new(b,0)}) end,fromOffset=function(a,b) return rec({X=UDim.new(0,a),Y=UDim.new(0,b)}) end}
for _,n in ipairs{'NumberSequence','ColorSequence','NumberRange','NumberSequenceKeypoint','ColorSequenceKeypoint','TweenInfo','Rect','Region3','Ray','PhysicalProperties','Font','OverlapParams','RaycastParams','BrickColor','Axes','Faces'} do
  _G[n]={new=function(...) return newStub() end,fromRGB=function() return newStub() end,fromEnum=function() return newStub() end,fromName=function() return newStub() end} end
-- Enum
local ENUM_VALUE={}
Enum=setmetatable({},{__index=function(t,tn) local et=setmetatable({},{__index=function(e,name)
  if name=='GetEnumItems' then return function() return {} end end
  local it=setmetatable({EnumType=tn,Name=name,Value=0},{__tostring=function() return 'Enum.'..tn..'.'..name end}) rawset(e,name,it) return it end})
  rawset(t,tn,et) return et end})
-- Random (xorshift, pas PCG de Roblox)
Random={new=function(seed)
  local s=floor(seed or os.time()) if s==0 then s=88172645463325252 end local self={}
  local function nxt() s=s~(s>>12) s=s~(s<<25) s=s~(s>>27) return s*2685821657736338717 end
  for _=1,4 do nxt() end
  function self:NextNumber(a,b) local r=(nxt()>>11)/9007199254740992.0 if a then return a+r*(b-a) end return r end
  function self:NextInteger(a,b) return a+floor(self:NextNumber()*(b-a+1)) end
  function self:NextUnitVector() local x,y,z=self:NextNumber(-1,1),self:NextNumber(-1,1),self:NextNumber(-1,1) return nv(x,y,z).Unit end
  function self:Shuffle(t) for i=#t,2,-1 do local j=self:NextInteger(1,i) t[i],t[j]=t[j],t[i] end end
  return self end}
-- libs
function math.clamp(x,a,b) return math.max(a,math.min(b,x)) end
function math.sign(x) return x>0 and 1 or (x<0 and -1 or 0) end
function math.round(x) return floor(x+0.5) end
function math.lerp(a,b,t) return a+(b-a)*t end
function math.noise(x,y,z) y=y or 0 z=z or 0 return (sin(x*12.9898+y*78.233+z*37.719)*43758.5453)%1*2-1 end
bit32={band=function(a,b) return (a&b)&0xffffffff end,bor=function(a,b) return (a|b)&0xffffffff end,bxor=function(a,b) return (a~b)&0xffffffff end,
 lshift=function(a,n) return (a<<n)&0xffffffff end,rshift=function(a,n) return (a&0xffffffff)>>n end,bnot=function(a) return (~a)&0xffffffff end}
function table.find(t,v) for i,x in ipairs(t) do if x==v then return i end end end
function table.create(n,v) local t={} for i=1,n do t[i]=v end return t end
function table.clear(t) for k in pairs(t) do t[k]=nil end end
function table.clone(t) local r={} for k,v in pairs(t) do r[k]=v end return r end
function table.freeze(t) return t end
function table.isfrozen() return false end
function string.split(s,sep) local r={} sep=sep or ',' for p in (s..sep):gmatch('(.-)'..sep:gsub('%p','%%%0')) do r[#r+1]=p end return r end
unpack=table.unpack
function typeof(x) local mt=getmetatable(x) if mt==V3 then return 'Vector3' elseif mt==CF then return 'CFrame' elseif mt==C3 then return 'Color3' elseif type(x)=='table' and rawget(x,'__cls') then return 'Instance' elseif type(x)=='table' and rawget(x,'EnumType') then return 'EnumItem' end return type(x) end
function tick() return os.clock() end time=tick
function warn(...) end
local oldprint=print
task={spawn=function(f,...) if type(f)=='function' then local ok,e=pcall(f,...) if not ok then oldprint('task err',e) end end return newStub() end,defer=function(f,...) if type(f)=='function' then pcall(f,...) end return newStub() end,delay=function() return newStub() end,wait=function() return 0 end,cancel=function() end}
wait=function() return 0 end
-- Instance
local ISA={Part={'BasePart','PVInstance','Instance'},WedgePart={'BasePart','PVInstance','Instance'},CornerWedgePart={'BasePart','PVInstance','Instance'},MeshPart={'BasePart','PVInstance','Instance'},TrussPart={'BasePart','PVInstance','Instance'},UnionOperation={'BasePart','PVInstance','Instance'},
 SpawnLocation={'Part','BasePart','PVInstance','Instance'},Model={'PVInstance','Instance'},Folder={'Instance'},ModuleScript={'LuaSourceContainer','Instance'},Script={'LuaSourceContainer','Instance'},LocalScript={'LuaSourceContainer','Instance'}}
local I={} local Im={}
local SIG={Touched=1,TouchEnded=1,Changed=1,ChildAdded=1,ChildRemoved=1,DescendantAdded=1,DescendantRemoving=1,AncestryChanged=1,Destroying=1,Triggered=1,PromptTriggered=1,Heartbeat=1,RenderStepped=1,Stepped=1,PlayerAdded=1,PlayerRemoving=1}
local function isBase(o) local c=rawget(o,'__cls') for _,x in ipairs(ISA[c] or {}) do if x=='BasePart' then return true end end return c=='BasePart' end
local function newInst(cls,name) return setmetatable({__cls=cls,__props={Name=name or cls},__kids={},__attrs={}},I) end
local function defaults(o,k)
  if not isBase(o) then return nil end
  local c=o.__cls
  if k=='Size' then return nv(4,1,2) elseif k=='CFrame' then return CFrame.new() elseif k=='Color' then return nc(163/255,162/255,165/255)
  elseif k=='Material' then return Enum.Material.Plastic elseif k=='Transparency' or k=='Reflectance' then return 0
  elseif k=='Anchored' or k=='Massless' then return false elseif k=='CanCollide' or k=='CanTouch' or k=='CanQuery' or k=='CastShadow' then return true
  elseif k=='Shape' then return Enum.PartType.Block elseif k=='TopSurface' then return Enum.SurfaceType.Studs elseif k=='BottomSurface' then return Enum.SurfaceType.Inlet
  elseif k=='FrontSurface' or k=='BackSurface' or k=='LeftSurface' or k=='RightSurface' then return Enum.SurfaceType.Smooth end end
function I.__index(t,k)
  local p=rawget(t,'__props') local v=p[k] if v~=nil then return v end
  if k=='ClassName' then return t.__cls elseif k=='Parent' then return rawget(t,'__parent') end
  if k=='Position' and isBase(t) then return (p.CFrame or CFrame.new()).Position end
  if k=='Orientation' or k=='Rotation' then return nv(0,0,0) end
  local m=Im[k] if m then return m end
  v=defaults(t,k) if v~=nil then return v end
  for _,c in ipairs(rawget(t,'__kids')) do if c.__props.Name==k then return c end end
  if SIG[k] then return newStub() end
  if rawget(t,'__stub') then return newStub() end
  return nil end
function I.__newindex(t,k,v)
  if k=='Parent' then
    local old=rawget(t,'__parent') if old then for i,c in ipairs(old.__kids) do if c==t then table.remove(old.__kids,i) break end end end
    rawset(t,'__parent',v) if v then v.__kids[#v.__kids+1]=t end return end
  if k=='Position' and isBase(t) then local c=t.CFrame local m={table.unpack(c)} m[1],m[2],m[3]=v.X,v.Y,v.Z t.__props.CFrame=CFrame.new(table.unpack(m)) return end
  t.__props[k]=v end
I.__tostring=function(t) return t.__props.Name end
function Im.GetChildren(o) return {table.unpack(o.__kids)} end
local function desc(o,out) for _,c in ipairs(o.__kids) do out[#out+1]=c desc(c,out) end return out end
function Im.GetDescendants(o) return desc(o,{}) end
function Im.FindFirstChild(o,n,rec) for _,c in ipairs(o.__kids) do if c.__props.Name==n then return c end end
  if rec then for _,d in ipairs(desc(o,{})) do if d.__props.Name==n then return d end end end return nil end
function Im.WaitForChild(o,n) return Im.FindFirstChild(o,n) end
function Im.FindFirstChildWhichIsA(o,c,rec) local l=rec and desc(o,{}) or o.__kids for _,x in ipairs(l) do if x:IsA(c) then return x end end end
function Im.FindFirstChildOfClass(o,c) for _,x in ipairs(o.__kids) do if x.__cls==c then return x end end end
function Im.IsA(o,c) if o.__cls==c or c=='Instance' then return true end for _,x in ipairs(ISA[o.__cls] or {}) do if x==c then return true end end return false end
function Im.IsDescendantOf(o,a) local p=rawget(o,'__parent') while p do if p==a then return true end p=rawget(p,'__parent') end return false end
function Im.GetFullName(o) local n=o.__props.Name local p=rawget(o,'__parent') while p and p~=game do n=p.__props.Name..'.'..n p=rawget(p,'__parent') end return n end
function Im.SetAttribute(o,k,v) o.__attrs[k]=v end
function Im.GetAttribute(o,k) return o.__attrs[k] end
function Im.GetAttributes(o) return table.clone(o.__attrs) end
function Im.Destroy(o) o.Parent=nil end
Im.Remove=Im.Destroy
function Im.ClearAllChildren(o) for _,c in ipairs({table.unpack(o.__kids)}) do c.Parent=nil end end
function Im.Clone(o) local n=newInst(o.__cls) for k,v in pairs(o.__props) do n.__props[k]=v end for k,v in pairs(o.__attrs) do n.__attrs[k]=v end
  n.__file=o.__file for _,c in ipairs(o.__kids) do local cc=c:Clone() cc.Parent=n end return n end
function Im.GetPivot(o)
  if isBase(o) then return o.CFrame end
  local pp=o.__props.PrimaryPart if pp then return pp.CFrame end
  if o.__props.WorldPivot then return o.__props.WorldPivot end
  local mn,mx for _,d in ipairs(desc(o,{})) do if isBase(d) then local p=d.CFrame.Position
    if not mn then mn=nv(p.X,p.Y,p.Z) mx=nv(p.X,p.Y,p.Z) else mn=mn:Min(p) mx=mx:Max(p) end end end
  if not mn then return CFrame.new() end
  local c=(mn+mx)*0.5 return CFrame.new(c.X,c.Y,c.Z) end
function Im.PivotTo(o,cf)
  if isBase(o) then o.__props.CFrame=cf return end
  local old=Im.GetPivot(o) local delta=cf*old:Inverse()
  for _,d in ipairs(desc(o,{})) do if isBase(d) then d.__props.CFrame=delta*d.CFrame end end
  o.__props.WorldPivot=cf end
function Im.SetPrimaryPartCFrame(o,cf) o:PivotTo(cf) end
function Im.GetBoundingBox(o) local mn,mx
  for _,d in ipairs(desc(o,{})) do if isBase(d) then local c,s=d.CFrame,d.Size
    local hx=(abs(c[4])*s.X+abs(c[5])*s.Y+abs(c[6])*s.Z)/2 local hy=(abs(c[7])*s.X+abs(c[8])*s.Y+abs(c[9])*s.Z)/2 local hz=(abs(c[10])*s.X+abs(c[11])*s.Y+abs(c[12])*s.Z)/2
    local a,b=nv(c[1]-hx,c[2]-hy,c[3]-hz),nv(c[1]+hx,c[2]+hy,c[3]+hz) if not mn then mn,mx=a,b else mn=mn:Min(a) mx=mx:Max(b) end end end
  if not mn then return CFrame.new(),nv(0,0,0) end
  local c=(mn+mx)*0.5 return CFrame.new(c.X,c.Y,c.Z),mx-mn end
function Im.GetExtentsSize(o) local _,s=Im.GetBoundingBox(o) return s end
function Im.ScaleTo(o) end
function Im.GetNetworkOwner() return nil end
function Im.SetNetworkOwner() end
function Im.GetMass() return 1 end
function Im.GetPropertyChangedSignal() return newStub() end
function Im.GetService(o,n) for _,c in ipairs(o.__kids) do if c.__cls==n or c.__props.Name==n then return c end end
  local s=newInst(n) s.__stub=true s.Parent=o return s end
function Im.IsServer() return true end function Im.IsClient() return false end function Im.IsStudio() return true end
Instance={new=function(cls,parent) local o=newInst(cls) if parent then o.Parent=parent end return o end}
game=newInst('DataModel','Game')
-- tree + require
local nodes={} local cache={}
local function loadModule(inst)
  local f=inst.__file if not f then return newStub() end
  if cache[inst] ~= nil then return cache[inst] end
  local fh=io.open('./lua/'..f..'.lua','r') if not fh then cache[inst]=newStub() return cache[inst] end
  local src=fh:read('a') fh:close()
  local env=setmetatable({script=inst},{__index=_G})
  local fn,err=load(src,'='..f,'t',env)
  if not fn then oldprint('COMPILE FAIL',f,err) cache[inst]=newStub() return cache[inst] end
  cache[inst]=false
  local ok,res=xpcall(fn,debug.traceback)
  if not ok then oldprint('MODULE FAIL',f,res) cache[inst]=newStub() return cache[inst] end
  cache[inst]=res==nil and true or res
  return cache[inst] end
function require(i) if type(i)=='table' and rawget(i,'__cls') then return loadModule(i) end return newStub() end
function loadTree(path)
  for line in io.lines(path) do
    local id,pid,cls,name,file=line:match('^(%-?%d+)\t(%-?%d+)\t([^\t]*)\t([^\t]*)\t?(.*)$')
    local o=newInst(cls,name) if file~='' then o.__file=file end nodes[tonumber(id)]=o o.__pid=tonumber(pid) end
  local ids={} for id in pairs(nodes) do ids[#ids+1]=id end table.sort(ids)
  for _,id in ipairs(ids) do local o=nodes[id] local p=nodes[o.__pid] o.Parent=p or game end
  workspace=game:GetService('Workspace') end
-- dump
function dumpWorkspace(path)
  local f=io.open(path,'w')
  for _,d in ipairs(workspace:GetDescendants()) do
    if isBase(d) then
      local c,s,col=d.CFrame,d.Size,d.Color
      local mesh='' for _,k in ipairs(d.__kids) do if k.__cls=='SpecialMesh' then mesh=tostring(k.__props.MeshType or '')..'|'..tostring((k.__props.Scale and k.__props.Scale.X) or 1)..','..tostring((k.__props.Scale and k.__props.Scale.Y) or 1)..','..tostring((k.__props.Scale and k.__props.Scale.Z) or 1) end end
      local p=d.__parent local path='' local n=0 while p and p~=workspace and n<4 do path=p.__props.Name..'/'..path p=p.__parent n=n+1 end
      f:write(table.concat({d.__cls,tostring(d.Shape),tostring(d.Material),d.Transparency,col.R,col.G,col.B,s.X,s.Y,s.Z,table.concat(c,' '),d.__props.Name,path,tostring(d.TopSurface),tostring(d.BottomSurface),tostring(d.CanCollide),mesh},'\t'),'\n')
    end
  end
  f:close() end
