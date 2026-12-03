t=int(input())
for i in range(t):
    s=input()
    if "0" not in s:
        print(len(s)**2)
        continue
    elif "1" not in s:
        print(0)
        continue
    s=s+s
    cmax=0
    count=0
    for j in s:
        if j=="1":
            count+=1
        else:
            count=0
        cmax=max(cmax,count)
    a=cmax+1
    if a%2==0:
        print(a**2//4)
    else:
        print((a//2)*(a//2+1))
    