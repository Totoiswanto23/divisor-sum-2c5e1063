import os,math
P=[p for p in range(2,100)if all(p%q for q in range(2,p))]
B=(2,325,9375,28178,450775,9780504,1795265022) # Miller-Rabin exact <2^64
def prime(n):
 d,s=n-1,0
 while d%2==0:d//=2;s+=1
 for a in B:
  if a%n==0:continue
  x=pow(a,d,n)
  if x in(1,n-1):continue
  for _ in range(s-1):
   x=x*x%n
   if x==n-1:break
  else:return False
 return True
def rho(n): # Pollard-Brent, restart on failure
 c=1
 while True:
  y,r,q,g=2,1,1,1
  while g==1:
   x=y
   for _ in range(r):y=(y*y+c)%n
   k=0
   while k<r and g==1:
    ys=y
    for _ in range(min(128,r-k)):y=(y*y+c)%n;q=q*(x-y)%n
    g=math.gcd(q,n);k+=128
   r*=2
  if g==n:
   g=1
   while g==1:ys=(ys*ys+c)%n;g=math.gcd(x-ys,n)
  if g<n:return g
  c+=1
def fac(n):
 f=[]
 for p in P:
  while n%p==0:f.append(p);n//=p
 if n==1:return f
 if prime(n):return f+[n]
 d=rho(n);return f+fac(d)+fac(n//d)
def sigma(n):
 f=fac(n);return math.prod((p**(f.count(p)+1)-1)//(p-1) for p in set(f))
i=os.getenv("MAKEFUN_INPUT_DIR","/input");o=os.getenv("MAKEFUN_OUTPUT_DIR","/output")
name=[x for x in os.listdir(i) if x.endswith(".in")][0]
d=open(i+"/"+name).read().split()
nums=list(map(int,d[1:1+int(d[0])]))
cache={n:sigma(n) for n in set(nums)}
open(o+"/"+name[:-3]+".out","w").write("\n".join(str(cache[n]) for n in nums)+"\n")
