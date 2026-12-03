t=int(input())
for i in range(t):
    n=int(input())
    l=list(map(int,input().split()))
    l.sort()
    ans=0
    tempsum=0
    count=0
    for j in l:
        if j<0:
            count+=1
            tempsum+=j
            if count==2:
                ans-=tempsum
                tempsum=0
                count=0
        elif j==0 and count==1:
            ans-=tempsum
            count=0
            tempsum=0
        elif j>0:
            if count==1:
                if abs(tempsum)>j:
                    ans=ans-tempsum-j
                else:
                    ans=ans+tempsum+j
                count=0
                tempsum=0
            else:
                ans+=j
    print(ans+tempsum)
    
            
                

