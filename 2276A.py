t=int(input())
for i in range(t):
    a,b=map(int,input().split())
    if b>=a:
        print(-1)
    elif a>=2*b:
        print(b)
    else:
        count=0
        while a-b>1:
            count+=1
            a-=2
            b-=1
        print(count+1) if a-b==1 else print(count)
