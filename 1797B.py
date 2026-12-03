t=int(input())
for i in range(t):
    n,k=map(int,input().split())
    l=[]
    for j in range(n):
        l.append(list(map(int,input().split())))
    count=0
    for j in range(n//2):
        a=l[j]
        b=l[n-1-j][::-1]
        for m in range(n):
            if a[m]!=b[m]:
                count+=1
    if n%2==1:
        a=l[n//2]
        for j in range(n//2):
            if a[j]!=a[n-1-j]:
                count+=1
    if k>=count and (n%2==1 or (k-count)%2==0):
        print("YES")
    else:
        print("NO")

    