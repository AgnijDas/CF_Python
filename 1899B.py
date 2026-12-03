import sys
sys.stdin.readline
t=int(input())
import math
def fac(n):
    fac=[]
    for j in range(1,math.isqrt(n)+1):
        if n%j==0:
            fac.append(j)
            if j!=n//j:
                fac.append(n//j)
    return fac
for i in range(t):
    n=int(input())
    l=list(map(int,input().split()))
    prefix=[0]
    for j in range(n):
        prefix.append(prefix[j]+l[j])
    f=fac(n)
    ans=0
    for j in f:
        s1=0
        s2=prefix[n]
        start=1
        end=j
        for k in range(n//j):
            s=prefix[end]-prefix[start-1]
            start+=j
            end+=j
            if s>s1:
                s1=s
            if s<s2:
                s2=s
        if (s1-s2)>ans:
            ans=s1-s2
    print(ans)

