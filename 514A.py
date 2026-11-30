s=input().strip()
ans=""
for i in s:
    d = int(i)
    if (d>=5 and d<=8) or (ans!="" and d==9):
        ans+=str(9-d)
    else:
        ans+=i
print(ans)