import sys
input=sys.stdin.readline
t=int(input())
for i in range(t):
    n,m,x,y=map(int,input().split())
    a=set(map(int,input().split()))
    b=set(map(int,input().split()))
    c=a.intersection(b)
    a=a-c
    b=b-c
    a=sorted(list(a),reverse=True)
    b=sorted(list(b),reverse=True)
    c=sorted(list(c),reverse=True)
    a=a[:n]
    b=b[:m]
    b.extend(c)
    a.extend(b)
    a.sort(reverse=True)
    print(sum(a[:n+m-1]))