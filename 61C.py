a,b=map(str,input().split())
a=int(a)
c=input()
c1=0
j=0
for i in c[::-1]:
    if i in "0123456789":
        c1+=(a**j)*int(i)
    else:
        c1+=(ord(i)-55)*(a**j)
    j+=1
if b=="R":
    a = [["", "I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX"],
    ["", "X", "XX", "XXX", "XL", "L", "LX", "LXX", "LXXX", "XC"],
    ["", "C", "CC", "CCC", "CD", "D", "DC", "DCC", "DCCC", "CM"],
    ["", "M", "MM", "MMM"]]
    j=0
    ans=""
    while c1>0:
        d=c1%10
        c1=c1//10
        ans=a[j][d]+ans
        j+=1
    print(ans)
else:
    b=int(b)
    digits="0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    ans=""
    while c1>0:
        d=c1%b
        c1=c1//b
        ans=digits[d]+ans
    print(ans if ans else "0")


