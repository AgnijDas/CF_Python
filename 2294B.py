t=int(input())
for i in range(t):
    x,k=map(int,input().split())
    j=k//2
    x_min=j*3+(k%2)*1
    x_max=j*5+(k%2)*3
    if (x<x_min or  x>x_max):
        print("NO")
    else:
        print("YES")

 
