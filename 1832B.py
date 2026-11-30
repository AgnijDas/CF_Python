t=int(input())
for i in range(t):
    n,k=map(int,input().split())
    l=list(map(int,input().split()))
    l.sort()
    a=[l[j]+l[j+1] for j in range(0,2*k-1,2)]
    s=sum(a)
    c=s
    e=-1
    while k>0:
        c=c+l[e]-a[k-1]
        e-=1
        k-=1
        if c<s:
            s=c
    print(sum(l)-s)