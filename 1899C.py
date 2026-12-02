t=int(input())
for i in range(t):
    n=int(input())
    l=list(map(int,input().split()))
    s=l[0]
    c=l[0]
    for j in range(1,n):
        if c<0 or ((l[j]^l[j-1])&1)==False:
            c=l[j]
        else:
            c+=l[j]
        if c>s:
            s=c
    print(s)
        