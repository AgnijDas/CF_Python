t=int(input())
for i in range(t):
    n,k=map(int,input().split())
    a=list(map(int,input().split()))
    b=list(map(int,input().split()))
    c=b[0]
    m=[]
    prefix=[0]
    for j in range(n):
        if c<b[j]:
            c=b[j]
        m.append(c)
        prefix.append(prefix[j]+a[j])
    prefix.remove(0)
    s=0
    if k>n:
        for j in range(n):
            c=prefix[n-j-1]+(k-n+j)*m[n-j-1]
            if c>s:
                s=c
        print(s)
    else:
        for j in range(k):
            c=prefix[k-j-1]+j*m[k-j-1]
            if c>s:
                s=c
        print(s)
