n=int(input())
a=list(map(int,input().split()))
sum=0
for i in range(1,n):
    if i>0:
        sum=sum+i
print(sum)