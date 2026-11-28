n,l=map(int,input().split())
a=list(map(int,input().split()))
a.sort()
d=0
for i in range(1,n):
    if a[i]-a[i-1]>d:
        d=a[i]-a[i-1]
c=max((a[0]-0),(l-a[-1]))
if c>d/2:
    print(c)
else:
    print(d/2)