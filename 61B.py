a=input().replace("_", "").replace(";", "").replace("-", "").lower()
b=input().replace("_", "").replace(";", "").replace("-", "").lower()
c=input().replace("_", "").replace(";", "").replace("-", "").lower()
n=int(input())
for i in range(n):
    d=input().replace("_", "").replace(";", "").replace("-", "").lower()
    if d==a+b+c or d==a+c+b or d==b+a+c or d==b+c+a or d==c+a+b or d==c+b+a:
        print("ACC")
    else:
        print("WA")