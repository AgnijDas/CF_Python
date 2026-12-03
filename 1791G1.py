t=int(input())
for i in range(t):
    n,c=map(int,input().split())
    l=list(map(int,input().split()))
    for j in range(n):
        l[j]=j+1+l[j]
    l.sort()
    count=0
    for j in range(n):
        if c>=l[j]:
            c-=l[j]
            count+=1
        else:
            break
    print(count)
    