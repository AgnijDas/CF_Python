t=int(input())
for i in range(t):
    n=int(input())
    s=input()
    c=n
    j=n-1
    while j>0:
        if s[j]!=s[j-1]:
            s=s[:j]+s[j+1:]
            c-=1
            if j==c:
                j-=1
        else:
            j-=1
    print(c)
