t=int(input())
for i in range(t):
    n,x=map(int,input().split())
    l=list(map(int,input().split()))
    l.sort()
    d={}
    for k in l:
        d[k]=d.get(k,0)+1
    l=sorted(d.keys())
    wot=0
    count=d[l[0]]
    check=0
    for j in range(1,len(l)):
        gap=l[j]-l[j-1]
        if gap*count+wot<x:
            wot+=gap*count
            count+=d[l[j]]
        else:
            print(l[j-1]+(x-wot)//count)
            check=1
            break
    if check==0:
        print(l[-1]+(x-wot)//count)
    