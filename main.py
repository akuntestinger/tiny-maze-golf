import glob
f,=glob.glob('/input/*');t=open(f).read().split()[1:];f=open(f'/output/{f[7:-3]}.out','w')
while t:
 R,C=map(int,t[:2]);g='#'.join(t[2:R+2])+'#'*-~C;t=t[R+2:];h=g.find;q=v={h('S')};d=0
 while q and{h('E')}-q:q={x+k for x in q for k in(1,-1,~C,-~C)if g[x+k]>'#'}-v;v|=q;d+=1
 print(q and d or-1,file=f)