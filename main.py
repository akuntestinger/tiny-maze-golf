import re,glob
f,=glob.glob('/input/*')
q=open('/out'+f[3:-2]+'out','w')
for c,g in re.findall(r' (\d+)(\D+)',open(f).read()):
 w=int(c)+1;o=dict(enumerate(g));f=[g.find('S')];e=g.find('E');d=0
 while f and e not in f:f=[x+y for x in f for y in(1,-1,w,-w)if o.pop(x+y,'')>'#'];d+=1
 print(d if f else-1,file=q)