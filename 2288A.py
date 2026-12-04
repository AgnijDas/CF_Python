t=int(input())
for i in range(t):
    x=int(input())
    m=x
    copy=x-1
    while copy>0:
        op=copy-1
        moves=copy
        h=x
        copy-=1
        while h>0 and moves>0:
            h-=moves
            moves-=1
            op+=1
        if h>0:
            break
        m=min(op,m)
    print(m)
