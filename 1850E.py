import math
t=int(input())
for i in range(t):
    n,c=map(int,input().split())
    l=list(map(int,input().split()))
    b=sum(l)
    x=[j**2 for j in l]
    x=(sum(x)-c)//4
    w=(-b+math.isqrt(b**2 - 4*n*x))//(2*n)
    print(w)