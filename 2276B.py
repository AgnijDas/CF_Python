t=int(input())
for i in range(t):
    s=input()
    count=1
    if "101" in s or "010" in s:
        count+=1
    if "000" in s or "111" in s:
        count+=1
    print(count)