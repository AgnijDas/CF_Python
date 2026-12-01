t=int(input())
for i in range(t):
    n=int(input())
    l=list(map(int,input().split()))
    l=[[l[j],j] for j in range(n)]
    l.sort()
    prefix=[0]
    for j in range(n):
        prefix.append(prefix[j]+l[j][0])
    prefix.remove(0)
    ans=[0]*n
    next=-1
    for j in range(n):
        if next<j:
            next=next+1
            while next<=n-2 and prefix[next]>=l[next+1][0]:
                next+=1
        ans[l[j][1]]=next
    print(*ans)