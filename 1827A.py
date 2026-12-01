t=int(input())
mod=10**9+7
for i in range(t):
    n=int(input())
    a=list(map(int,input().split()))
    b=list(map(int,input().split()))
    a.sort()
    b.sort()
    c=[]
    cur=0
    check=0
    for j in range(n):
        while cur<n and a[cur]<=b[j]:
            cur+=1
        c.append(n-cur)
    ans=1
    cur=0
    c=c[::-1]
    for j in c:
        ans=(ans*(j-cur))%mod
        cur+=1
    print(ans)
    