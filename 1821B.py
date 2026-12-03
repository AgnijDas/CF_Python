t=int(input())
for i in range(t):
    n=int(input())
    a=list(map(int,input().split()))
    b=list(map(int,input().split()))
    r=l=0
    cm=0
    count=1
    check=1 if b[0]!=a[0] else 0
    for j in range(1,n):
        if b[j]>=b[j-1]:
            count+=1
            if b[j]!=a[j]:
                check=1
        else:
            if check==1 and count>cm:
                cm=count
                r=j-1
                l=r-count+1
            check=0
            count=1
    if check==1 and count>cm:
        r=n-1
        l=r-count+1
    print(l+1,r+1)
    

    