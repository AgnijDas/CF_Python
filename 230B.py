import sys
import math
from functools import lru_cache
input=sys.stdin.readline
@lru_cache(maxsize=None)
def is_prime(n):
    if n<2:
        return False
    for j in range(2,math.isqrt(n)+1):
        if n%j==0:
            return False
    return True
n=int(input())
l=list(map(int,input().split()))
for j in l:
    if j%2==0:
        if j==4:
            print("YES")
        else:
            print("NO")
    else:
        r=math.isqrt(j)
        if j==r*r and is_prime(r):
            print("YES")
        else:
            print("NO")